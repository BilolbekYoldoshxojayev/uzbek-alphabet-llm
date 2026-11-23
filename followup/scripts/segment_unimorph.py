"""Deterministic morpheme segmentation of UniMorph Uzbek forms, driven by the tags (Yuval's 19 Nov suggestion).

Uzbek inflection is concatenative, so a form is the form of a smaller tag bundle plus one more suffix. Every border
comes from a paradigm cell that is a proper prefix of the form, never from a list of suffix spellings:
  nouns  stem | plural | possessive | case. Prefix chain: lemma < NOM;PL < NOM;NUM;PSS < the form.
  verbs  stem | tense-aspect | person | -lar. Within one tense-aspect cell (same tags apart from person, number and
         formality) the longest common prefix of the person forms ends the tense-aspect suffix; a member that is the
         form minus a final -lar gives the -lar border.
Similar in spirit to MorphyNet (Batsuren et al. 2021), which derives inflectional segmentations from paradigms.
A form whose expected prefix is missing or not a prefix (stem change) is counted and left out.

Also builds the hand-check sheet: 100 UniMorph forms and 100 FLORES words that the reform changes. FLORES words have
no tags, so they are pre-segmented with UzMorphAnalyser's stem and a suffix chain split by the suffixes seen in UniMorph
plus a short list of common derivational suffixes; these are only proposals for the hand check.

Output: results/2026-11-20/unimorph-segments.tsv, segmenter.md, handcheck-sample.csv
"""
import csv
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import RESEARCH as R, RESULTS  # noqa: E402
from uzbek import canon, to_new2026  # noqa: E402

OUT = RESULTS / "2026-11-20"
OUT.mkdir(parents=True, exist_ok=True)
U = R / "data/raw/unimorph/uzb"
PERSON = {"SG", "PL", "1", "2", "3", "INFM", "FRML"}
SIMPLE = (("oʻ", "ö"), ("gʻ", "ğ"), ("sh", "ş"), ("ch", "ç"))


def conv(w):
    for a, b in SIMPLE:
        w = w.replace(a, b)
    return w


def read(name):
    for line in (U / name).read_text(encoding="utf-8").splitlines():
        if line.count("\t") < 2:
            continue
        lemma, form, tags = line.split("\t")[:3]
        if " " in lemma or " " in form:
            continue
        yield canon(lemma.lower()), canon(form.lower()), frozenset(tags.split(";"))


def lcp(words):
    p = words[0]
    for w in words[1:]:
        while not w.startswith(p):
            p = p[:-1]
    return p


segs, bad = {}, Counter()       # form -> (lemma, pos, sorted border positions)


def add(form, lemma, pos, borders):
    borders = sorted(b for b in set(borders) if 0 < b < len(form))
    if not borders:
        bad["no suffix"] += 1
        return
    if form in segs and segs[form] is not None and segs[form][2] != borders:
        bad["two analyses"] += 1
        segs[form] = None
    elif form not in segs:
        segs[form] = (lemma, pos, borders)


# ---- nouns ------------------------------------------------------------------------------------------
cells = defaultdict(dict)
for lemma, form, tags in read("uzb"):
    cells[lemma][tags] = form
for lemma, cell in cells.items():
    for tags, form in cell.items():
        num = "PL" if "PL" in tags else "SG"
        pss = next((t for t in tags if t.startswith("PSS")), None)
        chain = [lemma]
        if num == "PL":
            chain.append(cell.get(frozenset({"N", "NOM", "PL"})))
        if pss:
            chain.append(cell.get(frozenset({"N", "NOM", num, pss})))
        chain.append(form)
        chain = [c for i, c in enumerate(chain) if i == 0 or c != chain[i - 1]]
        if None in chain or any(not b.startswith(a) for a, b in zip(chain, chain[1:])):
            bad["noun: stem change or missing cell"] += 1
            continue
        add(form, lemma, "N", [len(c) for c in chain[:-1]])

# ---- verbs ------------------------------------------------------------------------------------------
groups = defaultdict(list)          # (lemma, tense-aspect tags) -> forms
for lemma, form, tags in read("uzb_verbs"):
    groups[(lemma, tags - PERSON)].append(form)
for (lemma, _), forms in groups.items():
    stem = lemma[:-3] if lemma.endswith("moq") else lemma
    tam = lcp(forms)
    members = set(forms)
    for form in forms:
        if not form.startswith(stem) or len(stem) < 2:
            bad["verb: stem not a prefix"] += 1
            continue
        b = [len(stem)]
        if len(stem) < len(tam) < len(form):
            b.append(len(tam))
        if form.endswith("lar") and form[:-3] in members and len(form) - 3 > len(stem):
            b.append(len(form) - 3)
        add(form, lemma, "V", b)

segs = {f: s for f, s in segs.items() if s}


def show(word, borders):
    return "-".join(word[a:b] for a, b in zip([0] + borders, borders + [len(word)]))


# ---- old/new: borders must survive the conversion (a border inside sh/ch would change the word) -----
rows = []
new_forms, _ = to_new2026(sorted(segs))
for form, new in zip(sorted(segs), new_forms):
    lemma, pos, b = segs[form]
    if conv(form) != new:
        bad["irregular conversion"] += 1
        continue
    bn = [len(conv(form[:x])) for x in b]
    if "".join(conv(p) for p in show(form, b).split("-")) != new:
        bad["border inside a digraph"] += 1
        continue
    rows.append(dict(form=form, new=new, lemma=lemma, pos=pos, old_seg=show(form, b), new_seg=show(new, bn),
                     borders=",".join(map(str, b)), new_borders=",".join(map(str, bn))))
with open(OUT / "unimorph-segments.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t")
    w.writeheader()
    w.writerows(rows)

# ---- report -----------------------------------------------------------------------------------------
nb = Counter(len(r["borders"].split(",")) for r in rows)
morphs = Counter()
for r in rows:
    morphs.update(r["old_seg"].split("-")[1:])
changed = [r for r in rows if r["form"] != r["new"]]
rng = random.Random(0)
ex = rng.sample(rows, 12)
L = ["# Tag-driven segmentation of UniMorph Uzbek (20 Nov)", "",
     f"Segmented forms: {len(rows)} ({sum(r['pos'] == 'N' for r in rows)} noun, {sum(r['pos'] == 'V' for r in rows)} verb); "
     f"{len(changed)} contain a letter the reform changes.", f"Left out: {dict(bad)}.", "",
     "| borders per word | words |", "|--:|--:|"] + [f"| {k} | {v} |" for k, v in sorted(nb.items())] + [
     "", "Most frequent suffixes found: " + ", ".join(f"-{m} ({c})" for m, c in morphs.most_common(25)), "",
     "Random examples (old → new):", ""] + [f"- {r['old_seg']} → {r['new_seg']}" for r in ex] + [""]

# ---- hand-check sheet -------------------------------------------------------------------------------
from UzMorphAnalyser import UzMorphAnalyser  # noqa: E402

an = UzMorphAnalyser()
known = {m for m in morphs if m} | {"lik", "chi", "li", "siz", "gi", "dagi", "ki", "cha", "roq", "lash", "ish", "ib",
                                     "gan", "moq", "lari", "dir", "mi", "ga", "da", "dan", "ni", "ning", "lar", "sh",
                                     "ma", "mas", "sa", "ar", "adi", "ayotgan", "yotgan", "uvchi", "gach", "ay"}


def split_affix(a):
    """Fewest known pieces that cover the affix exactly; None if it cannot be covered."""
    best = {0: []}
    for i in range(len(a)):
        if i in best:
            for j in range(i + 1, len(a) + 1):
                if a[i:j] in known and (j not in best or len(best[i]) + 1 < len(best[j])):
                    best[j] = best[i] + [a[i:j]]
    return best.get(len(a))


def norm(s):
    return s.replace("‘", "ʻ").replace("’", "ʼ").replace("'", "ʼ")


flores, seen = [], set()
with open(R / "data/parallel/flores_dev/words_new2026.tsv", encoding="utf-8") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        o, n = row["word"], row["result"]
        if o in seen or o == n or not o.islower() or not o.replace("ʻ", "").replace("ʼ", "").isalpha() or len(o) < 4:
            continue
        seen.add(o)
        if conv(o) != n or o in segs:
            continue
        stem = norm(an.stem(o))
        if not (2 <= len(stem) < len(o)) or not o.startswith(stem):
            continue
        pieces = split_affix(o[len(stem):])
        flores.append((o, "-".join([stem] + (pieces or [o[len(stem):]])), "yes" if pieces is None else ""))
sheet = []
for pos, k in (("N", 30), ("V", 70)):
    pool = [r for r in changed if r["pos"] == pos]
    by_lemma = defaultdict(list)
    for r in pool:
        by_lemma[r["lemma"]].append(r)
    lemmas = rng.sample(sorted(by_lemma), min(k, len(by_lemma)))
    picks = [rng.choice(by_lemma[x]) for x in lemmas]
    picks += rng.sample([r for r in pool if r not in picks], k - len(picks))
    sheet += [("UniMorph " + ("noun" if pos == "N" else "verb"), r["form"], r["old_seg"], "") for r in picks]
sheet += [("FLORES", o, s, flag) for o, s, flag in rng.sample(flores, 100)]
with open(OUT / "handcheck-sample.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "source", "word", "proposed", "affix not split", "your answer (ok, or the right split)"])
    for i, (src, word, seg, flag) in enumerate(sheet, 1):
        w.writerow([i, src, word, seg, flag, ""])
L += [f"Hand-check sheet: {len(sheet)} words (100 UniMorph, 100 FLORES of {len(flores)} candidates); "
      f"{sum(1 for s in sheet if s[3])} FLORES proposals have an affix the splitter could not cover.", ""]
(OUT / "segmenter.md").write_text("\n".join(L), encoding="utf-8")
print("\n".join(L))
