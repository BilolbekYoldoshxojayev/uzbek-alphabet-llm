"""Kazakh, first look: token counts of the same text in Cyrillic and in the 2021 Latin alphabet.

Kazakh's change is different in kind from Uzbek's: the whole script changes (Cyrillic -> Latin), not four letters.
The transliteration below is letter by letter from the April 2021 alphabet (31 letters) as listed on
en.wikipedia.org/wiki/Kazakh_alphabets (read 16 Nov 2026). The spelling rules are not final, and real Latin Kazakh
will differ in loanwords, so this is an approximation. Text: FLORES-200 devtest, kaz_Cyrl (1,012 sentences).
"""
import os
import sys
from pathlib import Path

os.environ["HF_HUB_OFFLINE"] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import RESEARCH as R, RESULTS  # noqa: E402

OUT = RESULTS / "2026-11-16"
OUT.mkdir(parents=True, exist_ok=True)
LOWER = {"а": "a", "ә": "ä", "б": "b", "в": "v", "г": "g", "ғ": "ğ", "д": "d", "е": "e", "ё": "io", "ж": "j", "з": "z",
         "и": "i", "й": "i", "к": "k", "қ": "q", "л": "l", "м": "m", "н": "n", "ң": "ñ", "о": "o", "ө": "ö", "п": "p",
         "р": "r", "с": "s", "т": "t", "у": "u", "ұ": "ū", "ү": "ü", "ф": "f", "х": "h", "һ": "h", "ц": "ts", "ч": "tş",
         "ш": "ş", "щ": "ştş", "ъ": "", "ы": "y", "і": "ı", "ь": "", "э": "e", "ю": "iu", "я": "ia"}
UPPER_FIRST = {"i": "İ", "ı": "I"}                         # dotted İ for и/й, plain I for і


def to_latin(text):
    out = []
    for ch in text:
        low = ch.lower()
        if low not in LOWER:
            out.append(ch)
        elif ch == low:
            out.append(LOWER[low])
        else:
            t = "ı" if low == "і" else LOWER[low]
            out.append(UPPER_FIRST.get(t[:1], t[:1].upper()) + t[1:] if t else "")
    return "".join(out)


cyr = (R / "data/raw/flores200/flores200_dataset/devtest/kaz_Cyrl.devtest").read_text(encoding="utf-8").splitlines()
lat = [to_latin(x) for x in cyr]
(OUT / "kazakh-sample.md").write_text("# Kazakh FLORES devtest: first 10 sentences, Cyrillic and my 2021-Latin transliteration\n\n"
                                      + "\n\n".join(f"{a}\n\n{b}" for a, b in zip(cyr[:10], lat[:10])) + "\n", encoding="utf-8")


def hf(repo):
    from transformers import AutoTokenizer
    t = AutoTokenizer.from_pretrained(repo)
    return lambda lines: sum(len(e.ids) for e in t.backend_tokenizer.encode_batch(lines, add_special_tokens=False))


def tik(name):
    import tiktoken
    e = tiktoken.get_encoding(name)
    return lambda lines: sum(map(len, e.encode_ordinary_batch(lines)))


TOKS = [("GPT-4o (o200k)", lambda: tik("o200k_base")), ("GPT-4 (cl100k)", lambda: tik("cl100k_base")),
        ("Llama 3.x", lambda: hf("unsloth/Llama-3.2-1B-Instruct")), ("Qwen 2.5 / Qwen 3", lambda: hf("Qwen/Qwen2.5-7B-Instruct")),
        ("Gemma 3", lambda: hf("unsloth/gemma-3-4b-it")), ("Mistral Nemo", lambda: hf("unsloth/Mistral-Nemo-Instruct-2407")),
        ("DeepSeek V3", lambda: hf("deepseek-ai/DeepSeek-V3"))]
nc, nl = sum(map(len, cyr)), sum(map(len, lat))
bc, bl = sum(len(x.encode()) for x in cyr), sum(len(x.encode()) for x in lat)
L = ["# Kazakh, first look: Cyrillic vs the 2021 Latin alphabet", "",
     "Kazakh's change is a change of script (Cyrillic to Latin), not of four letters as in Uzbek. Text: FLORES-200 devtest,",
     "1,012 sentences, transliterated letter by letter with the April 2021 alphabet. The spelling rules are not final, so this",
     "is an approximation; see kazakh-sample.md for example sentences.", "",
     f"Characters: {nc:,} Cyrillic, {nl:,} Latin ({100 * (nl / nc - 1):+.1f}%). UTF-8 bytes: {bc:,} and {bl:,} ({100 * (bl / bc - 1):+.1f}%).", "",
     "| tokenizer | tokens, Cyrillic | tokens, Latin 2021 | change | tokens per character, Cyrillic | Latin |", "|:--|--:|--:|--:|--:|--:|"]
for name, mk in TOKS:
    try:
        f = mk()
    except Exception as ex:
        print(f"SKIPPED {name}: {type(ex).__name__}: {str(ex)[:100]}", flush=True)
        continue
    a, b = f(cyr), f(lat)
    L.append(f"| {name} | {a:,} | {b:,} | {100 * (b / a - 1):+.1f}% | {a / nc:.3f} | {b / nl:.3f} |")
    print(L[-1], flush=True)
L += ["", "For comparison, the first paper found that Uzbek in Cyrillic needs 10% to 56% more tokens than Uzbek in Latin."]
(OUT / "kazakh-first-look.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print(lat[0])
