"""Old vs new spelling: show the token pieces of the same word, for a manual morphology check."""
import csv
import os
import sys
from collections import Counter
from pathlib import Path

os.environ["HF_HUB_OFFLINE"] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import RESEARCH, RESULTS  # noqa: E402
R = RESEARCH
OUT = RESULTS / "tokenization-check.md"

# word (old spelling) -> my morpheme split (new spelling). To be verified by a native speaker.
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
SIMPLE = (("oʻ", "ö"), ("gʻ", "ğ"), ("sh", "ş"), ("ch", "ç"),
          ("Oʻ", "Ö"), ("Gʻ", "Ğ"), ("Sh", "Ş"), ("Ch", "Ç"))


def conv(w):
    for a, b in SIMPLE:
        w = w.replace(a, b)
    return w


def corpus_words(n=40):
    c, pair = Counter(), {}
    with open(R / "data/parallel/flores_dev/words_new2026.tsv", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["changed"] == "1" and len(row["word"]) >= 9 and row["word"].islower():
                c[row["word"]] += 1
                pair[row["word"]] = row["result"]
    return [(w, pair[w], k) for w, k in c.most_common(n)]


def scratch(name):
    from tokenizers import Tokenizer
    t = Tokenizer.from_file(str(R / f"results/train/scratch/tokenizer_{name}.json"))

    def f(w):
        enc = t.encode(" " + w, add_special_tokens=False)
        return [t.decode([i]) or t.id_to_token(i) for i in enc.ids]
    return f


def hf(repo):
    from transformers import AutoTokenizer
    t = AutoTokenizer.from_pretrained(repo)

    def f(w):
        ids = t.encode(" " + w, add_special_tokens=False)
        return [t.decode([i]) for i in ids]
    return f


def tik(name):
    import tiktoken
    e = tiktoken.get_encoding(name)

    def f(w):
        out = []
        for i in e.encode(" " + w):
            b = e.decode_single_token_bytes(i)
            try:
                out.append(b.decode("utf-8"))
            except UnicodeDecodeError:
                out.append("<" + b.hex() + ">")
        return out
    return f


def show(pieces):
    p = [x.replace("\ufffd", "<byte>") for x in pieces]
    p = [x.strip() if i == 0 else x for i, x in enumerate(p)]
    p = [x for x in p if x != ""]
    return "·".join(p), len(p)


TOKS = [
    ("Scratch, separate", lambda: (scratch("separate_old"), scratch("separate_new"))),
    ("Scratch, shared", lambda: (scratch("shared"),) * 2),
    ("Gemma 3", lambda: (hf("unsloth/gemma-3-4b-it"),) * 2),
    ("Qwen 2.5", lambda: (hf("Qwen/Qwen2.5-7B-Instruct"),) * 2),
    ("Llama 3.x", lambda: (hf("unsloth/Llama-3.2-1B-Instruct"),) * 2),
    ("GPT-4o (o200k)", lambda: (tik("o200k_base"),) * 2),
]

loaded = []
for name, mk in TOKS:
    try:
        loaded.append((name, *mk()))
    except Exception as ex:  # report, do not hide
        print(f"SKIPPED {name}: {type(ex).__name__}: {str(ex)[:120]}", file=sys.stderr)

hand = [(w, conv(w), HAND[w]) for w in HAND]
corp = corpus_words()
L = ["# Old vs new spelling: token pieces of the same word", "",
     "Pieces are separated by `·`. `<byte>` or `<c3..>` means the tokenizer cut a letter into raw UTF-8 bytes.",
     "Each word was tokenized with a leading space, as it appears inside a sentence.",
     "Scratch, separate = the old-spelling tokenizer on the old word and the new-spelling tokenizer on the new word.", ""]
totals = {n: [0, 0] for n, *_ in loaded}


def block(title, rows, third):
    L.extend([f"## {title}", ""])
    for old, new, extra in rows:
        L.extend([f"### {old} → {new}  ({third}: {extra})", "",
                  "| tokenizer | old pieces | n | new pieces | n |", "|:--|:--|--:|:--|--:|"])
        for name, fo, fn in loaded:
            a, na = show(fo(old))
            b, nb = show(fn(new))
            totals[name][0] += na
            totals[name][1] += nb
            L.append(f"| {name} | {a} | {na} | {b} | {nb} |")
        L.append("")


block("A. Hand-picked suffix-rich words", hand, "my morpheme split, please verify")
block("B. Most frequent long changed words in FLORES dev", corp, "count")
L.extend(["## Totals over all words above", "", "| tokenizer | old pieces | new pieces | change |", "|:--|--:|--:|--:|"])
for n, (a, b) in totals.items():
    L.append(f"| {n} | {a} | {b} | {100 * (b - a) / a:+.1f}% |")
OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
print("words:", len(hand), "+", len(corp), "| tokenizers:", [n for n, *_ in loaded])
print("\n".join(L[-len(totals) - 1:]))
