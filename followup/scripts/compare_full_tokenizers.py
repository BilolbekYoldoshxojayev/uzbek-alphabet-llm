"""Same words, cut by the 400M-character tokenizers and by the full-data (4.4B) tokenizers."""
import csv
import json
from collections import Counter
from pathlib import Path

from tokenizers import Tokenizer

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import RESEARCH, RESULTS  # noqa: E402
R = RESEARCH
OUT = RESULTS / "tokenization-full-data.md"
HAND = {
    "oʻqituvchilarimizdan": "öqi-t-uvçi-lar-imiz-dan",
    "ishlatilmoqda": "işla-t-il-moqda",
    "chiqarilgan": "çiq-ar-il-gan",
    "oʻzgartirishlar": "özgar-tir-iş-lar",
    "tushuntirish": "tuşun-tir-iş",
    "gʻalabasini": "ğalaba-si-ni",
    "koʻrsatilgan": "kör-sat-il-gan",
    "boshqarmasining": "boşqar-ma-si-ning",
    "oʻrganishmoqda": "örgan-iş-moqda",
    "toʻgʻrilash": "töğri-la-ş",
    "shaharlarimizda": "şahar-lar-imiz-da",
    "kechikishlar": "keç-ik-iş-lar",
    "yoʻlovchilarning": "yöl-ovçi-lar-ning",
    "togʻlarida": "toğ-lar-i-da",
    "qoʻshiqchilar": "qöşiq-çi-lar",
    "ishonchsizlik": "işon-ç-siz-lik",
    "choʻmilayotgan": "çöm-il-ayotgan",
    "bogʻchasidagi": "boğ-ça-si-da-gi",
    "oʻylamasdan": "öyla-mas-dan",
    "soʻzlashuvchilar": "söz-la-ş-uvçi-lar",
}
SIMPLE = (("oʻ", "ö"), ("gʻ", "ğ"), ("sh", "ş"), ("ch", "ç"))


def conv(w):
    for a, b in SIMPLE:
        w = w.replace(a, b)
    return w


def pieces(t, w):
    text = " " + w
    out = [text[a:b] for a, b in t.encode(text, add_special_tokens=False).offsets]
    out[0] = out[0].lstrip()
    return [p for p in out if p]


def cuts(ps):
    s, pos = set(), 0
    for p in ps[:-1]:
        pos += len(p)
        s.add(pos)
    return s


def new_cuts(old_ps):                     # cut positions of the old spelling, in new-spelling positions
    s, pre = set(), ""
    for p in old_ps[:-1]:
        pre += p
        s.add(len(conv(pre)))
    return s


T = {
    "400M": (Tokenizer.from_file(str(R / "results/train/scratch/tokenizer_separate_old.json")),
             Tokenizer.from_file(str(R / "results/train/scratch/tokenizer_separate_new.json"))),
    "4.4B": (Tokenizer.from_file(str(R / "data/train_full/tokenizer_full_old.json")),
             Tokenizer.from_file(str(R / "data/train_full/tokenizer_full_new.json"))),
}
build = json.loads((R / "data/train_full/build.json").read_text(encoding="utf-8"))

c, pair = Counter(), {}
with open(R / "data/parallel/flores_dev/words_new2026.tsv", encoding="utf-8") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        if row["changed"] == "1" and len(row["word"]) >= 9 and row["word"].islower():
            c[row["word"]] += 1
            pair[row["word"]] = row["result"]
hand = [(w, conv(w), g) for w, g in HAND.items()]
corp = [(w, pair[w], None) for w, _ in c.most_common(40)]

S = {k: dict(o=0, n=0, same=0, ho=0, hn=0, co=0, cn=0) for k in T}
body = []
for title, rows in (("A. Hand-picked suffix-rich words (morpheme splits are mine, not verified)", hand),
                    ("B. Most frequent long changed words in FLORES dev", corp)):
    body += [f"## {title}", "", "| word | data | old pieces | n | new pieces | n |", "|:--|:--|:--|--:|:--|--:|"]
    for o, n, g in rows:
        for k, (to, tn) in T.items():
            po, pn = pieces(to, o), pieces(tn, n)
            s = S[k]
            s["o"] += len(po); s["n"] += len(pn); s["same"] += new_cuts(po) == cuts(pn)
            if g:
                gold = cuts(g.split("-"))
                s["co"] += len(new_cuts(po)); s["cn"] += len(cuts(pn))
                s["ho"] += len(new_cuts(po) & gold); s["hn"] += len(cuts(pn) & gold)
            name = (f"{o} ({g})" if g else o) if k == "400M" else ""
            body.append(f"| {name} | {k} | {'·'.join(po)} | {len(po)} | {'·'.join(pn)} | {len(pn)} |")
    body.append("")

nw = len(hand) + len(corp)
L = ["# Old vs new spelling: tokenizers trained on 400M and on 4.4B characters", "",
     "BPE, 16,000 pieces, byte-level, one tokenizer per spelling. 400M = the tokenizers from the from-scratch experiment.",
     f"4.4B = all of FineWeb-2 Uzbek Latin after the Uzbek-only filter: {build['docs_kept']:,} documents, "
     f"{build['lines']:,} lines, {build['chars_old']:,} characters in old spelling, {build['chars_new']:,} in new.",
     f"Training time on 4.4B: old {build['tokenizer_old_seconds']} s, new {build['tokenizer_new_seconds']} s.", "",
     "## Summary", "",
     f"| data | old pieces ({nw} words) | new pieces | words cut in the same places | old cuts on a morpheme border (part A) | new cuts on a morpheme border (part A) |",
     "|:--|--:|--:|--:|--:|--:|"]
for k, s in S.items():
    L.append(f"| {k} | {s['o']} | {s['n']} | {s['same']} of {nw} | {s['ho']} of {s['co']} | {s['hn']} of {s['cn']} |")
L.append("")
OUT.write_text("\n".join(L + body) + "\n", encoding="utf-8")
print("\n".join(L[-4:]))
print(json.dumps(build))
