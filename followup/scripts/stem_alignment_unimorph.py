"""Stem-border alignment of token cuts, old vs new spelling, with UniMorph Uzbek as gold, plus significance.

Two word sets:
  1. UniMorph Uzbek forms (github.com/unimorph/uzb, cloned to data/raw/unimorph/uzb). The stem is the lemma
     (verbs: lemma without -moq), so the stem border is exact by construction.
  2. The 1,813 FLORES words of the 12 Nov run, gold from UzMorphAnalyser, now with the same tests.
Also reports how often UzMorphAnalyser gives the UniMorph stem, to measure the noise in the 12 Nov gold.
Tests: exact McNemar on "border hit" (old vs new, same word), and a 95% bootstrap interval that resamples
whole stems, because many words share one stem.
"""
import csv
import json
import math
import os
import random
import sys
from collections import defaultdict
from pathlib import Path

os.environ["HF_HUB_OFFLINE"] = "1"
from tokenizers import Tokenizer  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import RESEARCH as R, RESULTS  # noqa: E402
from uzbek import canon, to_new2026  # noqa: E402

OUT = RESULTS / "2026-11-16"
OUT.mkdir(parents=True, exist_ok=True)
SIMPLE = (("oʻ", "ö"), ("gʻ", "ğ"), ("sh", "ş"), ("ch", "ç"))


def conv(w):
    for a, b in SIMPLE:
        w = w.replace(a, b)
    return w


# ---- word set 1: UniMorph ----------------------------------------------------------------------
U = R / "data/raw/unimorph/uzb"
stems_of = defaultdict(set)
skip_u = {"multiword": 0, "stem_not_prefix": 0, "no_suffix": 0, "two_stems": 0, "irregular_conversion": 0}
for name, is_verb in (("uzb", False), ("uzb_verbs", True)):
    for line in (U / name).read_text(encoding="utf-8").splitlines():
        if line.count("\t") < 2:
            continue
        lemma, form = line.split("\t")[:2]
        if " " in lemma or " " in form:
            skip_u["multiword"] += 1
            continue
        lemma, form = canon(lemma.lower()), canon(form.lower())
        stem = lemma[:-3] if is_verb and lemma.endswith("moq") else lemma
        stems_of[form].add(stem)
forms = []
for form, stems in sorted(stems_of.items()):
    if len(stems) > 1:
        skip_u["two_stems"] += 1
        continue
    stem = next(iter(stems))
    if form == stem:
        skip_u["no_suffix"] += 1
    elif not form.startswith(stem) or len(stem) < 2:
        skip_u["stem_not_prefix"] += 1
    else:
        forms.append((form, stem))
new_forms, _ = to_new2026([f for f, _ in forms])
unimorph = []
for (o, stem), n in zip(forms, new_forms):
    if conv(o) != n:
        skip_u["irregular_conversion"] += 1
        continue
    unimorph.append((o, n, len(stem), len(conv(stem)), stem))
print(f"UniMorph words: {len(unimorph)}, skipped: {skip_u}", flush=True)

# ---- word set 2: FLORES words, gold from UzMorphAnalyser (as on 12 Nov) ---------------------------
from UzMorphAnalyser import UzMorphAnalyser  # noqa: E402

an = UzMorphAnalyser()


def norm(s):
    return s.replace("‘", "ʻ").replace("’", "ʼ").replace("'", "ʼ")


flores, seen = [], set()
with open(R / "data/parallel/flores_dev/words_new2026.tsv", encoding="utf-8") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        o, n = row["word"], row["result"]
        if o in seen or not o.islower() or not o.replace("ʻ", "").replace("ʼ", "").isalpha() or len(o) < 4:
            continue
        seen.add(o)
        if conv(o) != n:
            continue
        stem = norm(an.stem(o))
        if stem == o or len(stem) < 2 or not o.startswith(stem):
            continue
        flores.append((o, n, len(stem), len(conv(stem)), stem))
print(f"FLORES words: {len(flores)}", flush=True)

# ---- how good is the UzMorphAnalyser stem? Compare with UniMorph on the UniMorph words -----------
agree = {"same": 0, "analyser_shorter": 0, "analyser_longer": 0, "other": 0}
unimorph_analyser = []          # the UniMorph words with the analyser's stem as gold, to separate gold from word set
for o, n, bo, bn, stem in unimorph:
    try:
        s = norm(an.stem(o))
    except Exception:
        s = ""
    if o != n and 2 <= len(s) < len(o) and o.startswith(s):
        unimorph_analyser.append((o, n, len(s), len(conv(s)), s))
    key = "same" if s == stem else "analyser_shorter" if stem.startswith(s) and s else \
        "analyser_longer" if s.startswith(stem) else "other"
    agree[key] += 1
uni_stem = {o: stem for o, n, bo, bn, stem in unimorph}
both = [(o, stem, uni_stem[o]) for o, n, bo, bn, stem in flores if o in uni_stem]


# ---- tokenizers: each returns the set of cut positions (in characters) inside the word ----------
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
    ("Scratch 400M", lambda: (scratch(S / "tokenizer_separate_old.json"), scratch(S / "tokenizer_separate_new.json"))),
    ("Scratch 4.4B", lambda: (scratch(F / "tokenizer_full_old.json"), scratch(F / "tokenizer_full_new.json"))),
    ("Gemma 3", lambda: (hf("unsloth/gemma-3-4b-it"),) * 2),
    ("Qwen 2.5", lambda: (hf("Qwen/Qwen2.5-7B-Instruct"),) * 2),
    ("Llama 3.x", lambda: (hf("unsloth/Llama-3.2-1B-Instruct"),) * 2),
    ("GPT-4o (o200k)", lambda: (tik("o200k_base"),) * 2),
]


def mcnemar(b, c):
    n, k = b + c, min(b, c)
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def score(fo, fn, subset):
    """Per word: cuts, border hit, stem whole + hit, in both spellings; then totals, tests and intervals."""
    rows = []
    for o, n, bo, bn, stem in subset:
        co, cn = fo(o), fn(n)
        rows.append((stem, len(co), len(cn), bo in co, bn in cn,
                     bo in co and not any(c < bo for c in co), bn in cn and not any(c < bn for c in cn),
                     not co, not cn))
    N = len(rows)
    tot = [sum(r[i] for r in rows) for i in range(1, 9)]
    cuts_o, cuts_n, hit_o, hit_n, clean_o, clean_n, one_o, one_n = tot
    by_stem = defaultdict(lambda: [0, 0])
    for r in rows:
        by_stem[r[0]][0] += r[3] - r[4]
        by_stem[r[0]][1] += 1
    groups, rng, diffs = list(by_stem.values()), random.Random(0), []
    for _ in range(2000):
        pick = rng.choices(groups, k=len(groups))
        diffs.append(100 * sum(g[0] for g in pick) / sum(g[1] for g in pick))
    diffs.sort()

    def prf(hit, cuts):
        p, r = hit / max(cuts, 1), hit / N
        return 100 * p, 100 * r, 100 * 2 * p * r / max(p + r, 1e-9)
    return dict(n=N, stems=len(groups), old=prf(hit_o, cuts_o), new=prf(hit_n, cuts_n),
                clean_old=100 * clean_o / N, clean_new=100 * clean_n / N, one_old=100 * one_o / N, one_new=100 * one_n / N,
                cuts_old=cuts_o / N, cuts_new=cuts_n / N,
                p=mcnemar(sum(r[3] and not r[4] for r in rows), sum(r[4] and not r[3] for r in rows)),
                diff=100 * (hit_n - hit_o) / N, ci=(-diffs[1949], -diffs[50]))


SETS = [("UniMorph forms that change in the new alphabet", [w for w in unimorph if w[0] != w[1]]),
        ("All UniMorph forms", unimorph),
        ("The changing UniMorph forms again, but gold from UzMorphAnalyser", unimorph_analyser),
        ("FLORES words, gold from UzMorphAnalyser (the 12 Nov set)", flores)]
res = {title: {} for title, _ in SETS}
for name, mk in TOKS:
    try:
        fo, fn = mk()
    except Exception as ex:
        print(f"SKIPPED {name}: {type(ex).__name__}: {str(ex)[:100]}", flush=True)
        continue
    for title, subset in SETS:
        res[title][name] = score(fo, fn, subset)
    print(f"done {name}", flush=True)

L = ["# Do token cuts fall on the stem border? UniMorph gold, with significance tests", "",
     "Gold 1: UniMorph Uzbek (15 noun and about 430 verb paradigms). The stem is the lemma (verbs: the lemma without -moq),",
     "so the border between stem and suffixes is exact. Only one-word forms are used.",
     f"Words: {len(unimorph)}; of these {len(SETS[0][1])} contain a letter that changes. Skipped: {skip_u}.",
     "Gold 2: the 12 Nov set (FLORES words, stem from UzMorphAnalyser), repeated with the same tests.", "",
     "- **recall** = share of words with a cut exactly at the stem border (called \"border hit\" on 12 Nov).",
     "- **precision** = share of all cuts that are at the stem border. **F1** combines the two.",
     "- **stem whole + hit** = cut at the border and no cut inside the stem.",
     "- **new − old** = change in recall, in points, with a 95% interval from resampling whole stems (2,000 times).",
     "- **p** = exact McNemar test on recall, word by word. It treats words as independent, which they are not",
     "  (many forms share a stem), so trust the interval more.", ""]
for title, subset in SETS:
    L += [f"## {title} ({len(subset)} words)", "",
          "| tokenizer | recall old | new | new − old [95%] | p | precision old | new | F1 old | new | stem whole + hit old | new | cuts per word old | new |",
          "|:--|--:|--:|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|"]
    for name, r in res[title].items():
        L.append(f"| {name} | {r['old'][1]:.1f}% | {r['new'][1]:.1f}% | {r['diff']:+.1f} [{r['ci'][0]:+.1f}, {r['ci'][1]:+.1f}] | "
                 f"{r['p']:.3g} | {r['old'][0]:.1f}% | {r['new'][0]:.1f}% | {r['old'][2]:.1f} | {r['new'][2]:.1f} | "
                 f"{r['clean_old']:.1f}% | {r['clean_new']:.1f}% | {r['cuts_old']:.2f} | {r['cuts_new']:.2f} |")
    L.append("")
tot = sum(agree.values())
L += ["## How good was the 12 Nov gold?", "",
      f"UzMorphAnalyser's stem compared with the UniMorph stem on the {tot} UniMorph words:", "",
      "| analyser stem is | words | share |", "|:--|--:|--:|"]
L += [f"| {k.replace('_', ' ')} | {v} | {100 * v / tot:.1f}% |" for k, v in agree.items()]
L += ["", f"Only {len(both)} of the {len(flores)} FLORES words are also UniMorph forms"
      + (f"; the two golds give the same stem for {sum(a == b for _, a, b in both)} of them." if both else "."), ""]
(OUT / "morph-alignment-unimorph.md").write_text("\n".join(L) + "\n", encoding="utf-8")
(OUT / "morph-alignment-unimorph.json").write_text(json.dumps(
    {"skipped_unimorph": skip_u, "analyser_vs_unimorph": agree, "flores_in_unimorph": len(both), "results": res}, indent=1,
    ensure_ascii=False), encoding="utf-8")
print("\n".join(L))
