"""Alignment on the reviewed hand-check sample (results/2026-11-20/handcheck-answers.csv), old vs new spelling.

Gold: 200 words annotated by Claude and reviewed by Bilolbek (native speaker). '-' = inflectional border,
'+' = derivational border. Two views: inflectional borders only, and all borders. Also scores the segmenter's
proposals against the gold. Boundary precision/recall/F1, micro-averaged; the 95% interval for the F1 change
resamples words 2,000 times. Small sample: a sanity check, not a final result.
Output: results/2026-11-20/handcheck-alignment.md
"""
import csv
import os
import random
import sys
from pathlib import Path

os.environ["HF_HUB_OFFLINE"] = "1"
from tokenizers import Tokenizer  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import RESEARCH as R, RESULTS  # noqa: E402

OUT = RESULTS / "2026-11-20"
SIMPLE = (("oʻ", "ö"), ("gʻ", "ğ"), ("sh", "ş"), ("ch", "ç"))
KEY = "your answer (ok, or the right split)"


def conv(w):
    for a, b in SIMPLE:
        w = w.replace(a, b)
    return w


def borders(seg, marks):
    out, k = set(), 0
    for ch in seg:
        if ch in "-+":
            if ch in marks:
                out.add(k)
        else:
            k += 1
    return out


WORDS = []
for r in csv.DictReader(open(OUT / "handcheck-answers.csv", encoding="utf-8-sig")):
    if r[KEY] == "skip":
        continue
    gold = r["proposed"] if r[KEY] == "ok" else r[KEY]
    w = r["word"]
    WORDS.append(dict(src="UniMorph" if r["source"].startswith("UniMorph") else "FLORES", old=w, new=conv(w),
                      infl=borders(gold, "-"), all=borders(gold, "-+"), prop=borders(r["proposed"], "-")))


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


def to_new(w, bs):
    return {len(conv(w[:b])) for b in bs}


def f1(t):
    p, r = t[0] / max(t[1], 1), t[0] / max(t[2], 1)
    return 100 * 2 * p * r / max(p + r, 1e-9), 100 * p, 100 * r


def score(fo, fn, words, kind):
    per = []
    for w in words:
        go, gn = w[kind], to_new(w["old"], w[kind])
        co, cn = fo(w["old"]), fn(w["new"])
        per.append((len(co & go), len(co), len(go), len(cn & gn), len(cn), len(gn)))

    def tot(ps):
        s = [sum(p[i] for p in ps) for i in range(6)]
        return f1(s[:3]), f1(s[3:])
    o, n = tot(per)
    rng, d = random.Random(0), []
    for _ in range(2000):
        a, b = tot(rng.choices(per, k=len(per)))
        d.append(b[0] - a[0])
    d.sort()
    return o, n, (d[50], d[1949])


SETS = [("FLORES words (running text)", [w for w in WORDS if w["src"] == "FLORES"]),
        ("All reviewed words", WORDS)]
L = ["# Alignment on the reviewed hand-check sample (provisional gold: annotated by Claude, reviewed by Bilolbek)", "",
     f"{len(WORDS)} words (1 skipped). Inflection = '-' borders only; all = '-' and '+' borders. "
     "F1 of token cuts against gold borders; new − old with a 95% interval from resampling words.", "",
     "## How good were the segmenter's proposals?", "",
     "| words | inflectional borders exactly right | proposal F1 vs inflectional gold |", "|:--|--:|--:|"]
for src in ("UniMorph", "FLORES"):
    ws = [w for w in WORDS if w["src"] == src]
    t = [sum(len(w["prop"] & w["infl"]) for w in ws), sum(len(w["prop"]) for w in ws), sum(len(w["infl"]) for w in ws)]
    L.append(f"| {src} ({len(ws)}) | {sum(w['prop'] == w['infl'] for w in ws)} | {f1(t)[0]:.1f} |")
L.append("")
res = {}
for name, mk in TOKS:
    try:
        fo, fn = mk()
    except Exception as ex:
        print(f"SKIPPED {name}: {type(ex).__name__}: {str(ex)[:100]}", flush=True)
        continue
    res[name] = {(t, k): score(fo, fn, ws, k) for t, ws in SETS for k in ("infl", "all")}
    print("done", name, flush=True)
for title, ws in SETS:
    L += [f"## {title} ({len(ws)} words)", "",
          "| tokenizer | F1 inflection, old | new | new − old [95%] | F1 all borders, old | new | new − old [95%] |",
          "|:--|--:|--:|:--|--:|--:|:--|"]
    for name, r in res.items():
        a, b = r[(title, "infl")], r[(title, "all")]
        L.append(f"| {name} | {a[0][0]:.1f} | {a[1][0]:.1f} | {a[1][0] - a[0][0]:+.1f} [{a[2][0]:+.1f}, {a[2][1]:+.1f}] | "
                 f"{b[0][0]:.1f} | {b[1][0]:.1f} | {b[1][0] - b[0][0]:+.1f} [{b[2][0]:+.1f}, {b[2][1]:+.1f}] |")
    L.append("")
(OUT / "handcheck-alignment.md").write_text("\n".join(L), encoding="utf-8")
print("\n".join(L))
