"""Rényi efficiency of the token distribution, old vs new spelling (Zouhar et al. 2023, alpha = 2.5).

efficiency = H_alpha(unigram token distribution) / log(vocabulary size). Higher = the vocabulary is used more evenly.
Text: the held-out validation text of the experiment corpus (the same documents in both spellings).
"""
import math
import os
import sys
from collections import Counter
from pathlib import Path

os.environ["HF_HUB_OFFLINE"] = "1"
from tokenizers import Tokenizer  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import RESEARCH as R, RESULTS  # noqa: E402

ALPHA = 2.5
OUT = RESULTS / "2026-11-16"
OUT.mkdir(parents=True, exist_ok=True)
text = {sp: [x for x in (R / "data/train" / sp / "valid.txt").read_text(encoding="utf-8").splitlines() if x]
        for sp in ("old", "new")}


def scratch(path):
    t = Tokenizer.from_file(str(path))
    return (lambda lines: [i for e in t.encode_batch(lines) for i in e.ids]), t.get_vocab_size()


def hf(repo):
    from transformers import AutoTokenizer
    t = AutoTokenizer.from_pretrained(repo)
    return (lambda lines: [i for e in t.backend_tokenizer.encode_batch(lines, add_special_tokens=False) for i in e.ids]), len(t)


def tik(name):
    import tiktoken
    e = tiktoken.get_encoding(name)
    return (lambda lines: [i for x in e.encode_ordinary_batch(lines) for i in x]), e.n_vocab


S, F = R / "results/train/scratch", R / "data/train_full"
TOKS = [
    ("Scratch 400M, own vocabulary per spelling", lambda: (scratch(S / "tokenizer_separate_old.json"), scratch(S / "tokenizer_separate_new.json"))),
    ("Scratch 400M, one shared vocabulary", lambda: (scratch(S / "tokenizer_shared.json"),) * 2),
    ("Scratch 4.4B, own vocabulary per spelling", lambda: (scratch(F / "tokenizer_full_old.json"), scratch(F / "tokenizer_full_new.json"))),
    ("Gemma 3", lambda: (hf("unsloth/gemma-3-4b-it"),) * 2),
    ("Qwen 2.5", lambda: (hf("Qwen/Qwen2.5-7B-Instruct"),) * 2),
    ("Llama 3.x", lambda: (hf("unsloth/Llama-3.2-1B-Instruct"),) * 2),
    ("GPT-4o (o200k)", lambda: (tik("o200k_base"),) * 2),
]


def stats(enc, vocab, lines):
    c = Counter(enc(lines))
    n = sum(c.values())
    p = [v / n for v in c.values()]
    h_a = math.log(sum(x ** ALPHA for x in p)) / (1 - ALPHA)
    h_1 = -sum(x * math.log(x) for x in p)
    return n, len(c), h_a / math.log(vocab), h_1 / math.log(vocab), h_1 / math.log(2)


L = ["# Rényi efficiency, old vs new spelling", "",
     f"Rényi efficiency (alpha = {ALPHA}, Zouhar et al. 2023) = Rényi entropy of the token distribution divided by the log of the",
     "vocabulary size. Higher means the vocabulary is used more evenly. Text: the validation text of the experiment corpus",
     f"({len(text['old']):,} lines, the same documents in both spellings). For the pretrained tokenizers the value is low because",
     "most of their vocabulary is for other languages; compare old with new, not rows with each other.", "",
     "| tokenizer | tokens old | new | change | types used old | new | Rényi eff. old | new | Shannon eff. old | new | bits per token old | new |",
     "|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|"]
for name, mk in TOKS:
    try:
        (eo, vo), (en, vn) = mk()
    except Exception as ex:
        print(f"SKIPPED {name}: {type(ex).__name__}: {str(ex)[:100]}", flush=True)
        continue
    o, n = stats(eo, vo, text["old"]), stats(en, vn, text["new"])
    L.append(f"| {name} | {o[0]:,} | {n[0]:,} | {100 * (n[0] / o[0] - 1):+.2f}% | {o[1]:,} | {n[1]:,} | {o[2]:.4f} | {n[2]:.4f} | "
             f"{o[3]:.4f} | {n[3]:.4f} | {o[4]:.3f} | {n[4]:.3f} |")
    print(L[-1], flush=True)
(OUT / "renyi.md").write_text("\n".join(L) + "\n", encoding="utf-8")
