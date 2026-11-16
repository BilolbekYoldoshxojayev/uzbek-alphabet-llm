"""Convert a corpus to the new 2026 Uzbek alphabet, keeping an old-spelling copy aligned with it.

    python -X utf8 scripts/convert_corpus.py INPUT [--out DIR] [--text-field text] [--filter]

INPUT is a .txt file (one text per line), a .jsonl file (one JSON object per line, text in --text-field),
or a .parquet file (text in column --text-field). Output goes to DIR (default data/<input name>/):
  old.<ext>   the input with every apostrophe mark made the official okina ʻ / tutuq ʼ (as in the first study)
  new.<ext>   the same text in the new alphabet, line for line and record for record
  build.json  counts, converter statistics, and the checks below
.txt stays .txt; .jsonl and .parquet are written as .jsonl with all other fields kept.
--filter drops paragraphs that do not look like Uzbek (other scripts, Turkish letters, under 20 characters).
"""
import argparse
import json
import sys
import time
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import DATA  # noqa: E402
from uzbek import OKINA, TUTUQ, canon, to_new2026, uzbek_only  # noqa: E402

CHUNK = 200_000      # lines per converter call
WORKERS = 8          # converter calls in parallel
NEW_LETTERS = "öğşçÖĞŞÇ"


def read_records(path, field):
    """Yield (record, text). record is None for .txt input."""
    if path.suffix == ".txt":
        with open(path, encoding="utf-8") as f:
            for line in f:
                yield None, line.rstrip("\n")
    elif path.suffix == ".jsonl":
        with open(path, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    rec = json.loads(line)
                    yield rec, rec.get(field) or ""
    elif path.suffix == ".parquet":
        import pyarrow.parquet as pq
        for batch in pq.ParquetFile(path).iter_batches(batch_size=5000):
            for rec in batch.to_pylist():
                yield rec, rec.get(field) or ""
    else:
        sys.exit(f"unsupported input type {path.suffix}: use .txt, .jsonl or .parquet")


def prepare(text, use_filter, stats):
    lines = []
    for p in text.split("\n"):
        if use_filter and p.strip() and not uzbek_only(p.strip()):
            stats["paragraphs_dropped"] += 1
            continue
        lines.append(canon(p))
    return lines


def convert_chunk(docs):
    """docs: list of line lists. Returns the same shape in the new alphabet."""
    flat = [l for d in docs for l in d if l.strip()]
    new_flat, engine = to_new2026(flat) if flat else ([], "")
    it = iter(new_flat)
    return [[next(it) if l.strip() else l for l in d] for d in docs], engine


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--out")
    ap.add_argument("--text-field", default="text")
    ap.add_argument("--filter", action="store_true")
    a = ap.parse_args()
    src = Path(a.input)
    out = Path(a.out) if a.out else DATA / src.stem
    out.mkdir(parents=True, exist_ok=True)
    ext = ".txt" if src.suffix == ".txt" else ".jsonl"
    stats = {"records": 0, "lines": 0, "chars_old": 0, "chars_new": 0, "paragraphs_dropped": 0,
             "new_letters": 0, "okina_left_in_new": 0, "tutuq_in_new": 0, "engine": []}
    t0 = time.time()

    def write(recs, old_docs, new_docs, fo, fn):
        for rec, od, nd in zip(recs, old_docs, new_docs):
            o, n = "\n".join(od), "\n".join(nd)
            stats["records"] += 1
            stats["lines"] += len(od)
            stats["chars_old"] += len(o)
            stats["chars_new"] += len(n)
            stats["new_letters"] += sum(n.count(c) for c in NEW_LETTERS)
            stats["okina_left_in_new"] += n.count(OKINA)
            stats["tutuq_in_new"] += n.count(TUTUQ)
            if rec is None:
                fo.write(o + "\n")
                fn.write(n + "\n")
            else:
                fo.write(json.dumps({**rec, a.text_field: o}, ensure_ascii=False, default=str) + "\n")
                fn.write(json.dumps({**rec, a.text_field: n}, ensure_ascii=False, default=str) + "\n")

    with open(out / f"old{ext}", "w", encoding="utf-8") as fo, open(out / f"new{ext}", "w", encoding="utf-8") as fn, \
            ThreadPoolExecutor(WORKERS) as ex:
        pending = deque()

        def flush():
            recs, docs, fut = pending.popleft()
            new_docs, engine = fut.result()
            stats["engine"].append(engine)
            write(recs, docs, new_docs, fo, fn)
            print(f"{stats['records']:,} records, {stats['chars_old'] / 1e6:,.1f}M chars, {time.time() - t0:,.0f} s",
                  flush=True)

        recs, docs, n_lines = [], [], 0
        for rec, text in read_records(src, a.text_field):
            recs.append(rec)
            docs.append(prepare(text, a.filter, stats))
            n_lines += len(docs[-1])
            if n_lines >= CHUNK:
                pending.append((recs, docs, ex.submit(convert_chunk, docs)))
                recs, docs, n_lines = [], [], 0
                if len(pending) >= WORKERS:
                    flush()
        if docs:
            pending.append((recs, docs, ex.submit(convert_chunk, docs)))
        while pending:
            flush()

    stats["seconds"] = round(time.time() - t0, 1)
    stats["input"] = str(src)
    stats["filter"] = a.filter
    (out / "build.json").write_text(json.dumps(stats, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: v for k, v in stats.items() if k != "engine"}, ensure_ascii=False))
    # An okina left in the new text is a word the converter kept on purpose (names, abbreviations).
    # It should be rare; a lot of them means the old text was not cleaned as expected.
    if stats["chars_new"] and stats["okina_left_in_new"] > 0.001 * stats["chars_new"]:
        print("WARNING: many okina left in the new text; check a sample before sending it on.")


if __name__ == "__main__":
    main()
