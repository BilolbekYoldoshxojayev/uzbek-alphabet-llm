"""Train the same BPE (16k, byte-level, as in train_scratch.py) on growing slices of the corpus,
in old and new spelling, and print how the same words are cut at each size."""
import time
from pathlib import Path

from tokenizers import Tokenizer, decoders, models, pre_tokenizers, trainers

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import RESEARCH, RESULTS  # noqa: E402
R = RESEARCH
OUT = RESULTS / "tokenization-by-size.md"
STRIDES = [1000, 100, 10, 1]          # every k-th line: 0.1%, 1%, 10%, 100%
VOCAB = 16000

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


def lines(path, stride):
    with open(path, encoding="utf-8") as f:
        for i, l in enumerate(f):
            if i % stride == 0:
                yield l


def train(path, stride):
    t = Tokenizer(models.BPE())
    t.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    t.decoder = decoders.ByteLevel()
    t.train_from_iterator(lines(path, stride), trainers.BpeTrainer(
        vocab_size=VOCAB, special_tokens=["<|endoftext|>"],
        initial_alphabet=pre_tokenizers.ByteLevel.alphabet(), show_progress=False))
    return t


def pieces(t, w):
    text = " " + w
    enc = t.encode(text, add_special_tokens=False)
    out = [text[a:b] for a, b in enc.offsets]     # offsets are in characters of the input
    out[0] = out[0].lstrip()
    return [p for p in out if p]


def cuts(ps):
    s, pos = set(), 0
    for p in ps[:-1]:
        pos += len(p)
        s.add(pos)
    return s


def new_cuts(old_ps):                     # map cut positions in old spelling to new-spelling positions
    s, pre = set(), ""
    for p in old_ps[:-1]:
        pre += p
        s.add(len(conv(pre)))
    return s


words = [(w, conv(w), g) for w, g in HAND.items()]
for o, n, g in words:
    assert g.replace("-", "") == n, (o, n, g)

rows = {w: [] for w, _, _ in words}
summary = []
for stride in STRIDES:
    t0 = time.time()
    to = train(R / "data/train/old/train.txt", stride)
    tn = train(R / "data/train/new/train.txt", stride)
    sec = time.time() - t0
    nlines = sum(1 for _ in lines(R / "data/train/old/train.txt", stride))
    label = f"{100 / stride:g}% ({nlines:,} lines)"
    tot_o = tot_n = same = hit_o = hit_n = cut_o = cut_n = 0
    for o, n, g in words:
        po, pn = pieces(to, o), pieces(tn, n)
        assert "".join(po) == o and "".join(pn) == n, (po, pn)
        co, cn, gold = new_cuts(po), cuts(pn), cuts(g.split("-"))
        tot_o += len(po); tot_n += len(pn); same += co == cn
        cut_o += len(co); cut_n += len(cn); hit_o += len(co & gold); hit_n += len(cn & gold)
        rows[o].append((label, "·".join(po), len(po), "·".join(pn), len(pn)))
    summary.append((label, tot_o, tot_n, same, f"{hit_o}/{cut_o}", f"{hit_n}/{cut_n}", f"{sec:.0f} s"))
    print(summary[-1], flush=True)

L = ["# How the same words are cut as the tokenizer sees more data", "",
     f"BPE, {VOCAB:,} pieces, byte-level, same settings as the from-scratch experiment. One tokenizer per spelling per size.",
     "Sizes are every 1000th, 100th, 10th and every line of the training corpus (393 MB).",
     "Pieces are separated by `·`. Morpheme splits are mine and not verified.", "",
     "## Summary over the 20 words", "",
     "| data | old pieces | new pieces | words cut in the same places | old cuts on a morpheme border | new cuts on a morpheme border | training time, both |",
     "|:--|--:|--:|--:|--:|--:|--:|"]
L += [f"| {a} | {b} | {c} | {d} of {len(words)} | {e} | {f} | {g} |" for a, b, c, d, e, f, g in summary]
L.append("")
for o, n, g in words:
    L += [f"## {o} → {n}  (morphemes: {g})", "", "| data | old pieces | n | new pieces | n |", "|:--|:--|--:|:--|--:|"]
    L += [f"| {a} | {b} | {c} | {d} | {e} |" for a, b, c, d, e in rows[o]]
    L.append("")
OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
