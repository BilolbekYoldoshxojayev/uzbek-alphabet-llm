"""Stem-boundary alignment of token cuts, old vs new spelling.
Gold: stem from UzMorphAnalyser 0.0.22 (rule-based). For each suffixed word, is there a token cut
exactly between stem and suffixes, and is the stem left uncut?"""
import csv
import os
import sys
from pathlib import Path

os.environ["HF_HUB_OFFLINE"] = "1"
from UzMorphAnalyser import UzMorphAnalyser  # noqa: E402
from tokenizers import Tokenizer  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import RESEARCH, RESULTS  # noqa: E402
R = RESEARCH
OUT = RESULTS / "morph-alignment.md"
SIMPLE = (("oʻ", "ö"), ("gʻ", "ğ"), ("sh", "ş"), ("ch", "ç"))


def conv(w):
    for a, b in SIMPLE:
        w = w.replace(a, b)
    return w


def norm(s):
    return s.replace("‘", "ʻ").replace("’", "ʼ").replace("'", "ʼ")


# ---- words and gold stem boundary -------------------------------------------------------------
an = UzMorphAnalyser()
seen, words, skipped = set(), [], {"no_suffix": 0, "stem_not_prefix": 0, "irregular_conversion": 0, "error": 0}
with open(R / "data/parallel/flores_dev/words_new2026.tsv", encoding="utf-8") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        o, n = row["word"], row["result"]
        if o in seen or not o.islower() or not o.replace("ʻ", "").replace("ʼ", "").isalpha() or len(o) < 4:
            continue
        seen.add(o)
        if conv(o) != n:
            skipped["irregular_conversion"] += 1
            continue
        try:
            stem = norm(an.stem(o))
        except Exception:
            skipped["error"] += 1
            continue
        if stem == o or len(stem) < 2:
            skipped["no_suffix"] += 1
            continue
        if not o.startswith(stem):
            skipped["stem_not_prefix"] += 1
            continue
        words.append((o, n, len(stem), len(conv(stem)), n != o))
print(f"suffixed words: {len(words)}, skipped: {skipped}", flush=True)


# ---- tokenizers: each returns the set of cut positions (in characters) inside the word ---------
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


S = R / "results/train/scratch"
F = R / "data/train_full"
TOKS = [
    ("Scratch 400M", lambda: (scratch(S / "tokenizer_separate_old.json"), scratch(S / "tokenizer_separate_new.json"))),
    ("Scratch 4.4B", lambda: (scratch(F / "tokenizer_full_old.json"), scratch(F / "tokenizer_full_new.json"))),
    ("Gemma 3", lambda: (hf("unsloth/gemma-3-4b-it"),) * 2),
    ("Qwen 2.5", lambda: (hf("Qwen/Qwen2.5-7B-Instruct"),) * 2),
    ("Llama 3.x", lambda: (hf("unsloth/Llama-3.2-1B-Instruct"),) * 2),
    ("GPT-4o (o200k)", lambda: (tik("o200k_base"),) * 2),
]


def score(fo, fn, subset):
    r = dict(n=0, hit_o=0, hit_n=0, clean_o=0, clean_n=0, one_o=0, one_n=0, cuts_o=0, cuts_n=0)
    for o, n, bo, bn, changed in subset:
        co, cn = fo(o), fn(n)
        r["n"] += 1
        r["cuts_o"] += len(co); r["cuts_n"] += len(cn)
        r["one_o"] += not co; r["one_n"] += not cn
        r["hit_o"] += bo in co; r["hit_n"] += bn in cn
        r["clean_o"] += bo in co and not any(c < bo for c in co)      # cut at the border and stem in one piece
        r["clean_n"] += bn in cn and not any(c < bn for c in cn)
    return r


def pct(a, b):
    return f"{100 * a / b:.1f}%"


changed = [w for w in words if w[4]]
L = ["# Do token cuts fall on the stem border? Old vs new spelling", "",
     "Gold: the stem given by UzMorphAnalyser 0.0.22 (rule-based, Salaev). Only the border between stem and suffixes is checked,",
     "not the borders between suffixes. Words: unique lowercase words of FLORES dev that the analyser splits into stem + suffix.",
     f"Suffixed words: {len(words)}; of these {len(changed)} contain a letter that changes in the new alphabet. Skipped: {skipped}.", "",
     "- **border hit** = there is a cut exactly between stem and suffixes.",
     "- **stem whole + hit** = border hit and no cut inside the stem.",
     "- **one piece** = the whole word is a single token, so no border can be hit.", ""]
for title, subset in (("Words that change in the new alphabet", changed), ("All suffixed words", words)):
    L += [f"## {title} ({len(subset)})", "",
          "| tokenizer | border hit, old | new | stem whole + hit, old | new | one piece, old | new | cuts per word, old | new |",
          "|:--|--:|--:|--:|--:|--:|--:|--:|--:|"]
    for name, mk in TOKS:
        try:
            fo, fn = mk()
        except Exception as ex:
            print(f"SKIPPED {name}: {type(ex).__name__}: {str(ex)[:100]}", flush=True)
            continue
        r = score(fo, fn, subset)
        L.append(f"| {name} | {pct(r['hit_o'], r['n'])} | {pct(r['hit_n'], r['n'])} | {pct(r['clean_o'], r['n'])} | "
                 f"{pct(r['clean_n'], r['n'])} | {pct(r['one_o'], r['n'])} | {pct(r['one_n'], r['n'])} | "
                 f"{r['cuts_o'] / r['n']:.2f} | {r['cuts_n'] / r['n']:.2f} |")
    L.append("")
L += ["## Sample of gold stems, to check by hand", "", "| word | stem + suffixes |", "|:--|:--|"]
L += [f"| {o} | {o[:bo]} + {o[bo:]} |" for o, n, bo, bn, ch in changed[::max(1, len(changed) // 40)]]
OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L[9:9 + 2 * (len(TOKS) + 5)]))
