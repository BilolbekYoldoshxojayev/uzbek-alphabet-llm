"""Where do the from-scratch models spend their bits? Per-word surprisal, old vs new spelling.

Uses the first paper's 12 trained models (results/train/scratch/*/model) and, if present, the mixed-spelling
models of train_mixed.py. For every validation word: bits the model needs for it. Then:
  1. bits per word, per character and per UTF-8 byte;
  2. the same split into words the reform changes and words it leaves alone (paired, word by word);
  3. cross-spelling: a shared-vocabulary model trained on one spelling, tested on the other;
  4. a model trained on half old, half new documents, tested on both.
Evaluation is chunked as in scripts/train_scratch.py (512-token chunks, first token of a chunk not scored).
"""
import json
import math
import random
import re
import sys
from pathlib import Path

import numpy as np
import torch
from tokenizers import Tokenizer
from transformers import GPT2LMHeadModel

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import DATA, RESEARCH as R, RESULTS  # noqa: E402

CTX, BATCH = 512, 8
OUT = RESULTS / "2026-11-16"
OUT.mkdir(parents=True, exist_ok=True)
S = R / "results/train/scratch"


def docs_of(path):
    docs, cur = [], []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line:
            cur.append(line)
        elif cur:
            docs.append("\n".join(cur))
            cur = []
    return docs


docs = {sp: docs_of(R / "data/train" / sp / "valid.txt") for sp in ("old", "new")}
assert len(docs["old"]) == len(docs["new"])
keep = [i for i, (a, b) in enumerate(zip(docs["old"], docs["new"])) if len(a.split()) == len(b.split())]
docs = {sp: [d[i] for i in keep] for sp, d in docs.items()}
words = {sp: [w for d in docs[sp] for w in d.split()] for sp in docs}
W = len(words["old"])
changed = np.array([a != b for a, b in zip(words["old"], words["new"])])
doc_of_word = np.repeat(np.arange(len(keep)), [len(d.split()) for d in docs["old"]])
chars = {sp: sum(map(len, docs[sp])) for sp in docs}
nbytes = {sp: sum(len(d.encode("utf-8")) for d in docs[sp]) for sp in docs}
print(f"{len(keep)} documents, {W:,} words, {changed.mean():.1%} changed by the reform", flush=True)


def word_bits(model_dir, tok_path, sp):
    """Bits per validation word (array of length W) for one model on the text in spelling sp."""
    tok = Tokenizer.from_file(str(tok_path))
    eot = tok.token_to_id("<|endoftext|>")
    ids, wid, base = [], [], 0
    for d, enc in zip(docs[sp], tok.encode_batch(docs[sp])):
        nxt = np.empty(len(d) + 1, dtype=np.int64)          # for each character: index of the word it is in or before
        k = len(d.split())
        nxt[:] = k - 1
        for j, m in enumerate(re.finditer(r"\S+", d)):
            nxt[(0 if j == 0 else prev_end):m.end()] = j
            prev_end = m.end()
        for a, b in enc.offsets:
            p = a
            while p < b - 1 and d[p].isspace():
                p += 1
            wid.append(base + nxt[p])
        ids += enc.ids + [eot]
        wid.append(-1)                                       # end-of-document token: counted in the total only
        base += k
    n = len(ids) // CTX
    x = torch.tensor(ids[: n * CTX]).view(n, CTX)
    wid = np.array(wid[: n * CTX]).reshape(n, CTX)
    model = GPT2LMHeadModel.from_pretrained(model_dir).cuda().eval()
    bits = np.zeros((n, CTX))
    with torch.no_grad():
        for i in range(0, n, BATCH):
            xb = x[i:i + BATCH].cuda()
            with torch.autocast("cuda", dtype=torch.bfloat16):
                logits = model(input_ids=xb).logits
            nll = torch.nn.functional.cross_entropy(logits[:, :-1].float().transpose(1, 2), xb[:, 1:], reduction="none")
            bits[i:i + BATCH, 1:] = (nll / math.log(2)).cpu().numpy()
    del model
    torch.cuda.empty_cache()
    flat_w, flat_b = wid.ravel(), bits.ravel()
    per_word = np.bincount(flat_w[flat_w >= 0], weights=flat_b[flat_w >= 0], minlength=W)
    covered = np.zeros(W, dtype=bool)
    covered[: flat_w.max() + 1] = True                       # words after the last full chunk are not scored
    return per_word, covered, flat_b.sum(), len(ids) / (n * CTX)


runs = {}                                                    # (model name, test spelling) -> per-word bits
meta = {}
cover = np.ones(W, dtype=bool)                               # words scored in every run
jobs = []
for mode in ("separate", "shared"):
    for sp in ("old", "new"):
        for seed in (42, 43, 44):
            d = S / f"{mode}_{sp}_s{seed}"
            jobs.append((f"{mode}_{sp}", seed, d / "model", d / "tokenizer.json", [sp] if mode == "separate" else ["old", "new"]))
for seed in (42, 43, 44):
    d = DATA / "mixed" / f"mixed_s{seed}" / "model"
    if d.exists():
        jobs.append(("mixed", seed, d, S / "tokenizer_shared.json", ["old", "new"]))
for name, seed, mdir, tpath, tests in jobs:
    for sp in tests:
        pw, cov, total, scale = word_bits(mdir, tpath, sp)
        runs[(name, seed, sp)] = pw
        n_cov = cov.sum()
        meta[f"{name}|{seed}|{sp}"] = {
            "bits_per_word": pw[cov].sum() / n_cov, "bits_per_word_with_eot": total / n_cov,
            "bits_per_char": total * scale / chars[sp], "bits_per_byte": total * scale / nbytes[sp],
            "changed_words": pw[cov & changed].mean(), "unchanged_words": pw[cov & ~changed].mean()}
        cover &= cov
        print(name, seed, sp, {k: round(float(v), 4) for k, v in meta[f"{name}|{seed}|{sp}"].items()}, flush=True)
(OUT / "lm-eval.json").write_text(json.dumps({k: {a: float(b) for a, b in v.items()} for k, v in meta.items()}, indent=1),
                                  encoding="utf-8")


def seeds_of(name):
    return sorted({s for n, s, _ in runs if n == name})


def avg(name, sp, key):
    v = [meta[f"{name}|{s}|{sp}"][key] for s in seeds_of(name)]
    return f"{np.mean(v):.3f} ({min(v):.3f}–{max(v):.3f})" if v else "—"


def paired(a, b, mask):
    """Mean per-word difference b − a (seed-averaged), with a 95% interval from resampling documents."""
    sa, sb = seeds_of(a[0]), seeds_of(b[0])
    diff = np.mean([runs[(b[0], s, b[1])] for s in sb], 0) - np.mean([runs[(a[0], s, a[1])] for s in sa], 0)
    m = mask & cover
    nd = len(keep)
    num, den = np.bincount(doc_of_word[m], weights=diff[m], minlength=nd), np.bincount(doc_of_word[m], minlength=nd)
    rng, bs = np.random.default_rng(0), []
    for _ in range(2000):
        pick = rng.integers(0, nd, nd)
        bs.append(num[pick].sum() / den[pick].sum())
    lo, hi = np.percentile(bs, [2.5, 97.5])
    per_seed = [float((runs[(b[0], s, b[1])] - runs[(a[0], s, a[1])])[m].mean()) for s in sa if s in sb]
    return f"{diff[m].mean():+.3f} [{lo:+.3f}, {hi:+.3f}]", ", ".join(f"{x:+.3f}" for x in per_seed)


L = ["# Per-word surprisal of the from-scratch models, old vs new spelling", "",
     "Models: the first paper's 98M-parameter GPT-2 models (3 seeds each, 200M characters, one epoch), plus models trained on a",
     "half-old, half-new mix of the same documents. Validation text: " f"{len(keep)} documents, {W:,} words;",
     f"the reform changes {changed.mean():.1%} of the words. Values are means over seeds, with the lowest and highest seed in brackets.",
     "Lower is better.", "",
     "## 1. Bits per word, character and byte", "",
     "A word is the same unit in both spellings. Characters and bytes are not: the new text has "
     f"{100 * (chars['new'] / chars['old'] - 1):+.2f}% characters and {100 * (nbytes['new'] / nbytes['old'] - 1):+.2f}% UTF-8 bytes.", "",
     "| model trained on | tested on | bits per word | bits per character | bits per byte |", "|:--|:--|--:|--:|--:|"]
for name, label in (("separate_old", "old, own vocabulary"), ("separate_new", "new, own vocabulary"),
                    ("shared_old", "old, shared vocabulary"), ("shared_new", "new, shared vocabulary")):
    sp = name.split("_")[1]
    L.append(f"| {label} | {sp} | {avg(name, sp, 'bits_per_word_with_eot')} | {avg(name, sp, 'bits_per_char')} | {avg(name, sp, 'bits_per_byte')} |")
L += ["", "## 2. Words the reform changes vs words it leaves alone", "",
      "Bits per word, each model on its own spelling. \"new − old\" is the paired difference on the same words, with a 95% interval",
      "from resampling documents (seeds averaged first), then the three per-seed differences.", "",
      "| vocabulary | words | old model | new model | new − old [95%] | per seed |", "|:--|:--|--:|--:|:--|:--|"]
for mode in ("separate", "shared"):
    for label, mask, key in (("changed by the reform", changed, "changed_words"), ("unchanged", ~changed, "unchanged_words")):
        d, ps = paired((f"{mode}_old", "old"), (f"{mode}_new", "new"), mask)
        L.append(f"| {'own per spelling' if mode == 'separate' else 'shared'} | {label} | {avg(f'{mode}_old', 'old', key)} | "
                 f"{avg(f'{mode}_new', 'new', key)} | {d} | {ps} |")
L += ["", "## 3. Trained on one spelling, tested on the other (shared vocabulary)", "",
      "| model trained on | tested on | bits per word, all | changed words | unchanged words |", "|:--|:--|--:|--:|--:|"]
rows = [("shared_old", "old", "old"), ("shared_old", "new", "old"), ("shared_new", "new", "new"), ("shared_new", "old", "new")]
if seeds_of("mixed"):
    rows += [("mixed", "old", "half old, half new"), ("mixed", "new", "half old, half new")]
for name, sp, label in rows:
    L.append(f"| {label} | {sp} | {avg(name, sp, 'bits_per_word')} | {avg(name, sp, 'changed_words')} | {avg(name, sp, 'unchanged_words')} |")
if seeds_of("mixed"):
    L += ["", f"## 4. Cost of training on mixed spelling (seeds {seeds_of('mixed')})", "",
          "Paired difference in bits per word, mixed model minus the model trained on that spelling only.", "",
          "| tested on | words | mixed − single-spelling [95%] | per seed |", "|:--|:--|:--|:--|"]
    for sp in ("old", "new"):
        for label, mask in (("all", np.ones(W, bool)), ("changed by the reform", changed), ("unchanged", ~changed)):
            d, ps = paired((f"shared_{sp}", sp), ("mixed", sp), mask)
            L.append(f"| {sp} | {label} | {d} | {ps} |")
(OUT / "lm-eval.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
