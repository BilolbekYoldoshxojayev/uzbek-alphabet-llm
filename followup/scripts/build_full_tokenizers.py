"""All of FineWeb-2 uzn_Latn -> Uzbek-only old/new text on disk -> one 16k BPE tokenizer per spelling.

    python -X utf8 scripts/build_full_tokenizers.py [--max-docs N] [--out DIR]
Streams the parquet, so memory stays small. Does not touch data/train or results/train/scratch.
"""
import argparse
import json
import sys
import time
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pyarrow.parquet as pq
from tokenizers import Tokenizer, decoders, models, pre_tokenizers, trainers

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import RESEARCH  # noqa: E402
from uzbek import canon, to_new2026, uzbek_only  # noqa: E402

ROOT = RESEARCH
SRC = ROOT / "data/raw/fineweb2/data/uzn_Latn/train/000_00000.parquet"
MIN_SCORE = 0.99                 # FineWeb-2 language-ID confidence that the document is Uzbek
CHUNK = 200_000                  # lines per converter call
WORKERS = 8


def chunks(max_docs, stats):
    buf = []
    f = pq.ParquetFile(SRC)
    for batch in f.iter_batches(batch_size=5000, columns=["text", "language_score"]):
        for text, score in zip(batch.column(0).to_pylist(), batch.column(1).to_pylist()):
            stats["docs_seen"] += 1
            if score < MIN_SCORE:
                stats["docs_low_score"] += 1
                continue
            kept = False
            for p in text.split("\n"):
                p = p.strip()
                if not p:
                    continue
                if uzbek_only(p):
                    buf.append(canon(p))
                    kept = True
                else:
                    stats["paras_dropped"] += 1
            stats["docs_kept"] += kept
            if len(buf) >= CHUNK:
                yield buf
                buf = []
            if max_docs and stats["docs_seen"] >= max_docs:
                if buf:
                    yield buf
                return
    if buf:
        yield buf


def train(path, out):
    def it():
        with open(path, encoding="utf-8") as fh:
            yield from fh
    t = Tokenizer(models.BPE())
    t.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    t.decoder = decoders.ByteLevel()
    t.train_from_iterator(it(), trainers.BpeTrainer(
        vocab_size=16000, special_tokens=["<|endoftext|>"],
        initial_alphabet=pre_tokenizers.ByteLevel.alphabet(), show_progress=False))
    t.save(str(out))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-docs", type=int, default=0)
    ap.add_argument("--out", default=str(ROOT / "data/train_full"))
    a = ap.parse_args()
    out = Path(a.out)
    (out / "old").mkdir(parents=True, exist_ok=True)
    (out / "new").mkdir(parents=True, exist_ok=True)
    logf = open(out / "progress.log", "a", encoding="utf-8")

    def log(msg):
        line = f"{time.strftime('%H:%M:%S')} {msg}"
        print(line, flush=True)
        logf.write(line + "\n")
        logf.flush()

    stats = {"docs_seen": 0, "docs_low_score": 0, "docs_kept": 0, "paras_dropped": 0,
             "lines": 0, "chars_old": 0, "chars_new": 0}
    t0 = time.time()
    with open(out / "old/train.txt", "w", encoding="utf-8") as fo, \
            open(out / "new/train.txt", "w", encoding="utf-8") as fn, ThreadPoolExecutor(WORKERS) as ex:
        pending = deque()

        def flush_one():
            old, fut = pending.popleft()
            new, _ = fut.result()
            fo.write("\n".join(old) + "\n")
            fn.write("\n".join(new) + "\n")
            stats["lines"] += len(old)
            stats["chars_old"] += sum(map(len, old))
            stats["chars_new"] += sum(map(len, new))
            log(f"[convert] {stats['docs_seen']:,} docs read, {stats['lines']:,} lines written, "
                f"{stats['chars_old'] / 1e6:,.0f}M chars, {time.time() - t0:,.0f} s")

        for old in chunks(a.max_docs, stats):
            pending.append((old, ex.submit(to_new2026, old)))
            if len(pending) >= WORKERS:
                flush_one()
        while pending:
            flush_one()
    stats["convert_seconds"] = round(time.time() - t0, 1)
    log(f"[convert] done {json.dumps(stats)}")

    for name in ("old", "new"):
        t1 = time.time()
        train(out / name / "train.txt", out / f"tokenizer_full_{name}.json")
        stats[f"tokenizer_{name}_seconds"] = round(time.time() - t1, 1)
        log(f"[tokenizer] {name} trained in {stats[f'tokenizer_{name}_seconds']} s")
    (out / "build.json").write_text(json.dumps(stats, indent=1), encoding="utf-8")
    log("[all] finished")


if __name__ == "__main__":
    main()
