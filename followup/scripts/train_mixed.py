"""Transition period: one model trained on text where half the documents are in the old spelling and half in the new.

    python -X utf8 followup/scripts/train_mixed.py --seed 42

Same setup as the first paper's from-scratch runs (scripts/train_scratch.py, shared tokenizer, first 200M
old-spelling characters, 98M-parameter GPT-2, one epoch), so the result is comparable with shared_old_s* and
shared_new_s*. Each document is in exactly one spelling, picked by a fixed coin flip (the same for every seed).
Validation: bits per word on the old-spelling and on the new-spelling validation text.
Writes followup/results/2026-11-16/mixed/mixed_s<seed>.json and the model to followup/data/mixed/.
"""
import argparse
import json
import math
import random
import sys
import time
from pathlib import Path

import torch
from tokenizers import Tokenizer
from transformers import GPT2Config, GPT2LMHeadModel

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import DATA, RESEARCH, RESULTS  # noqa: E402

CHARS, CTX, BATCH, ACCUM, LR, EVAL_EVERY = 200_000_000, 512, 16, 4, 6e-4, 200


def docs_of(path):
    docs, cur = [], []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line:
            cur.append(line)
        elif cur:
            docs.append("\n".join(cur))
            cur = []
    return docs


ap = argparse.ArgumentParser()
ap.add_argument("--seed", type=int, default=42)
args = ap.parse_args()
torch.manual_seed(args.seed)
out = RESULTS / "2026-11-16" / "mixed"
out.mkdir(parents=True, exist_ok=True)

T = RESEARCH / "data/train"
old, new = docs_of(T / "old/train.txt"), docs_of(T / "new/train.txt")
total = n_docs = 0
for x in old:
    total += len(x)
    n_docs += 1
    if total >= CHARS:
        break
coin = random.Random(0)
picks = [coin.random() < 0.5 for _ in range(n_docs)]          # True = old spelling
train_docs = [old[i] if p else new[i] for i, p in enumerate(picks)]
n_old = sum(picks)
del old, new

tok = Tokenizer.from_file(str(RESEARCH / "results/train/scratch/tokenizer_shared.json"))
eot = tok.token_to_id("<|endoftext|>")


def pack(ds):
    ids = []
    for enc in tok.encode_batch(ds):
        ids += enc.ids + [eot]
    n = len(ids) // CTX
    return torch.tensor(ids[: n * CTX]).view(n, CTX), len(ids)


train, n_tok = pack(train_docs)
valid = {}
for sp in ("old", "new"):
    vd = docs_of(T / sp / "valid.txt")
    v, n_v = pack(vd)
    valid[sp] = (v, n_v, sum(len(x.split()) for x in vd))
print(f"mixed s{args.seed}: {n_docs} docs ({n_old} old, {n_docs - n_old} new), {n_tok:,} tokens, {len(train):,} sequences", flush=True)

cfg = GPT2Config(vocab_size=tok.get_vocab_size(), n_positions=CTX, n_embd=768, n_layer=12, n_head=12,
                 bos_token_id=eot, eos_token_id=eot)
model = GPT2LMHeadModel(cfg).cuda()
opt = torch.optim.AdamW(model.parameters(), lr=LR, betas=(0.9, 0.95), weight_decay=0.1)
per_step = BATCH * ACCUM
steps = len(train) // per_step
warm = max(1, steps // 50)
sched = torch.optim.lr_scheduler.LambdaLR(
    opt, lambda s: (s + 1) / warm if s < warm else 0.5 * (1 + math.cos(math.pi * (s - warm) / max(1, steps - warm))))
order = torch.randperm(len(train), generator=torch.Generator().manual_seed(args.seed))


@torch.no_grad()
def bits_per_word(sp):
    v, n_v, words = valid[sp]
    model.eval()
    nll = 0.0
    for i in range(0, len(v), BATCH):
        x = v[i:i + BATCH].cuda()
        with torch.autocast("cuda", dtype=torch.bfloat16):
            loss = model(input_ids=x, labels=x).loss
        nll += loss.float().item() * (x.numel() - x.shape[0])
    model.train()
    return nll / math.log(2) / (v.numel() / n_v * words)


curve, t0 = [], time.time()
model.train()
for step in range(steps):
    for k in range(ACCUM):
        idx = order[(step * ACCUM + k) * BATCH:(step * ACCUM + k + 1) * BATCH]
        x = train[idx].cuda()
        with torch.autocast("cuda", dtype=torch.bfloat16):
            loss = model(input_ids=x, labels=x).loss / ACCUM
        loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    sched.step()
    opt.zero_grad(set_to_none=True)
    if (step + 1) % EVAL_EVERY == 0 or step + 1 == steps:
        row = {"step": step + 1, "minutes": round((time.time() - t0) / 60, 1),
               "valid_bits_per_word_old": round(bits_per_word("old"), 4),
               "valid_bits_per_word_new": round(bits_per_word("new"), 4)}
        curve.append(row)
        print(f"mixed s{args.seed}: {row}", flush=True)

model.save_pretrained(DATA / "mixed" / f"mixed_s{args.seed}" / "model")
(out / f"mixed_s{args.seed}.json").write_text(json.dumps(
    {"seed": args.seed, "train_docs": n_docs, "docs_old": n_old, "docs_new": n_docs - n_old, "train_tokens": n_tok,
     "steps": steps, "minutes": curve[-1]["minutes"], "curve": curve,
     "final_bits_per_word_old": curve[-1]["valid_bits_per_word_old"],
     "final_bits_per_word_new": curve[-1]["valid_bits_per_word_new"]}, indent=1), encoding="utf-8")
print(f"mixed s{args.seed}: DONE", flush=True)
