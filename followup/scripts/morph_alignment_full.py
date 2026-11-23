"""Section 3.7 again, but with every morpheme border from segment_unimorph.py as gold, not only the stem border.

Boundary precision, recall and F1 over all borders (micro-averaged), old vs new spelling, same tokenizers as 3.7.
Exact = the token cuts are exactly the gold borders. The 95% interval for the F1 change resamples whole lemmas 2,000 times.
Gold is provisional until the hand check (handcheck-sample.csv) is done.
Output: results/2026-11-20/morph-alignment-full.md
"""
import csv
import os
import random
import sys
from collections import defaultdict
from pathlib import Path

os.environ["HF_HUB_OFFLINE"] = "1"
from tokenizers import Tokenizer  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import RESEARCH as R, RESULTS  # noqa: E402

OUT = RESULTS / "2026-11-20"
with open(OUT / "unimorph-segments.tsv", encoding="utf-8") as f:
    WORDS = [(r["form"], r["new"], r["lemma"], r["pos"], {int(x) for x in r["borders"].split(",")},
              {int(x) for x in r["new_borders"].split(",")}) for r in csv.DictReader(f, delimiter="\t")]


def scratch(path):
    t = Tokenizer.from_file(str(path))
    return lambda w: {a - 1 for a, _ in t.encode(" " + w, add_special_tokens=False).offsets if a > 1}


def hf(repo):
    from transformers import AutoTokenizer
    t = AutoTokenizer.from_pretrained(repo)
    return lambda w: {a - 1 for a, _ in t(" " + w, add_special_tokens=False, return_offsets_mapping=True)["offset_mapping"] if a > 1}


def tik(name):
    import tiktoken
    e = tiktoken.get_encoding(name)
    return lambda w: {a - 1 for a in e.decode_with_offsets(e.encode(" " + w))[1] if a > 1}


S, F = R / "results/train/scratch", R / "data/train_full"
TOKS = [
    ("My BPE, 400M chars", lambda: (scratch(S / "tokenizer_separate_old.json"), scratch(S / "tokenizer_separate_new.json"))),
    ("My BPE, 4.4B chars", lambda: (scratch(F / "tokenizer_full_old.json"), scratch(F / "tokenizer_full_new.json"))),
    ("Gemma 3", lambda: (hf("unsloth/gemma-3-4b-it"),) * 2),
    ("Qwen 2.5", lambda: (hf("Qwen/Qwen2.5-7B-Instruct"),) * 2),
    ("Llama 3.x", lambda: (hf("unsloth/Llama-3.2-1B-Instruct"),) * 2),
    ("GPT-4o", lambda: (tik("o200k_base"),) * 2),
]


def f1(c):
    p, r = c[0] / max(c[1], 1), c[0] / max(c[2], 1)
    return 100 * p, 100 * r, 100 * 2 * p * r / max(p + r, 1e-9)


def score(fo, fn, words):
    per_lemma = defaultdict(lambda: [0] * 8)        # hit, cuts, gold, exact: old then new
    for o, n, lemma, _, bo, bn in words:
        co, cn = fo(o), fn(n)
        c = per_lemma[lemma]
        for k, (cut, gold) in enumerate(((co, bo), (cn, bn))):
            c[4 * k] += len(cut & gold)
            c[4 * k + 1] += len(cut)
            c[4 * k + 2] += len(gold)
            c[4 * k + 3] += cut == gold
    groups = list(per_lemma.values())

    def stats(gs):
        t = [sum(g[i] for g in gs) for i in range(8)]
        return f1(t[0:3]), f1(t[4:7]), t[3], t[7]
    old, new, ex_o, ex_n = stats(groups)
    rng, d = random.Random(0), []
    for _ in range(2000):
        a, b, _, _ = stats(rng.choices(groups, k=len(groups)))
        d.append(b[2] - a[2])
    d.sort()
    return dict(old=old, new=new, diff=new[2] - old[2], ci=(d[50], d[1949]),
                exact=(100 * ex_o / len(words), 100 * ex_n / len(words)), lemmas=len(groups))


changed = [w for w in WORDS if w[0] != w[1]]
SETS = [("UniMorph forms the reform changes", changed),
        ("Nouns only (changed)", [w for w in changed if w[3] == "N"]),
        ("Verbs only (changed)", [w for w in changed if w[3] == "V"])]
L = ["# Morpheme-border alignment with every border as gold (20 Nov, provisional)", "",
     "Gold: tag-driven segmentation of UniMorph Uzbek (segmenter.md), not yet hand-checked. "
     "Precision = share of token cuts that fall on a gold border; recall = share of gold borders that get a cut; "
     "F1 combines them. Exact = the token cuts are exactly the gold borders. "
     "New − old is the F1 change, 95% interval from resampling lemmas 2,000 times.", ""]
res = {t: {} for t, _ in SETS}
for name, mk in TOKS:
    try:
        fo, fn = mk()
    except Exception as ex:
        print(f"SKIPPED {name}: {type(ex).__name__}: {str(ex)[:100]}", flush=True)
        continue
    for title, ws in SETS:
        res[title][name] = score(fo, fn, ws)
    print("done", name, flush=True)
for title, ws in SETS:
    L += [f"## {title} ({len(ws)} words, {sum(len(w[4]) for w in ws)} borders)", "",
          "| tokenizer | precision old | new | recall old | new | F1 old | new | new − old [95%] | exact old | new |",
          "|:--|--:|--:|--:|--:|--:|--:|:--|--:|--:|"]
    for name, r in res[title].items():
        o, n = r["old"], r["new"]
        L.append(f"| {name} | {o[0]:.1f} | {n[0]:.1f} | {o[1]:.1f} | {n[1]:.1f} | {o[2]:.1f} | {n[2]:.1f} | "
                 f"{r['diff']:+.1f} [{r['ci'][0]:+.1f}, {r['ci'][1]:+.1f}] | {r['exact'][0]:.1f}% | {r['exact'][1]:.1f}% |")
    L.append("")
(OUT / "morph-alignment-full.md").write_text("\n".join(L), encoding="utf-8")
print("\n".join(L))
