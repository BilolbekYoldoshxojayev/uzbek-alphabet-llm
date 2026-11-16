"""Different cuts or unfamiliar spelling? A per-question look at the Belebele accuracy loss.

Every word the reform changes is unfamiliar to the model. Only some of them are also cut into tokens at different
places than before. If the loss came from the changed cuts, questions with many "changed word, different cuts" should
lose more than questions with many "changed word, same cuts".

For each question and each model run of the first paper (results/rq2/<run>/latin_okina.jsonl and new2026.jsonl):
  y      = change in the log-probability of the correct answer (new alphabet − official Latin), normalised over A–D;
  x_same = changed words whose cuts are the same in both spellings, per 100 words of the prompt text;
  x_diff = changed words whose cuts differ, per 100 words.
Then least squares y ~ x_same + x_diff, with 95% intervals from resampling questions (2,000 times).
Words are tokenized one at a time with a leading space, as in extra_nov10/seg_analysis.py.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

os.environ["HF_HUB_OFFLINE"] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paths import RESEARCH as R, RESULTS  # noqa: E402

OUT = RESULTS / "2026-11-16"
OUT.mkdir(parents=True, exist_ok=True)
B = R / "data/parallel/belebele_uzn"
FIELDS = ("flores_passage", "question", "mc_answer1", "mc_answer2", "mc_answer3", "mc_answer4")
DIGRAPH = {"sh": "ş", "ch": "ç", "oʻ": "ö", "gʻ": "ğ"}
PUNCT = '.,;:!?"()«»“”'
RUNS = [("Gemma 3 4B (bf16)", "unsloth__gemma-3-4b-it", "unsloth/gemma-3-4b-it"),
        ("Gemma 3 4B (4-bit)", "unsloth__gemma-3-4b-it__4bit", "unsloth/gemma-3-4b-it"),
        ("Qwen 2.5 7B", "Qwen__Qwen2.5-7B-Instruct__4bit", "Qwen/Qwen2.5-7B-Instruct"),
        ("Llama 3.1 8B", "unsloth__Llama-3.1-8B-Instruct__4bit", "unsloth/Llama-3.2-1B-Instruct"),
        ("Qwen 3 8B", "Qwen__Qwen3-8B__4bit", "Qwen/Qwen2.5-7B-Instruct"),
        ("Gemma 3 12B", "unsloth__gemma-3-12b-it__4bit", "unsloth/gemma-3-4b-it"),
        ("Mistral Nemo 12B", "unsloth__Mistral-Nemo-Instruct-2407__4bit", "unsloth/Mistral-Nemo-Instruct-2407")]


def rows(path):
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x]


def boundaries(word, tok):
    """Cut positions inside a word, in characters; x.5 = a cut inside a character. None if no round trip."""
    ids = tok.encode(" " + word, add_special_tokens=False)
    if tok.decode(ids).strip() != word:
        return None
    pos = []
    for k in range(1, len(ids)):
        pre = tok.decode(ids[:k]).lstrip()
        pos.append(len(pre.rstrip("�")) + 0.5 if pre.endswith("�") else len(pre))
    return {p for p in pos if p > 0}


def align(old, new):
    """Old character position -> new character position, or None if the two words do not line up."""
    m, i, j = {0: 0}, 0, 0
    while i < len(old) and j < len(new):
        if old[i:i + 2].lower() in DIGRAPH and new[j].lower() == DIGRAPH[old[i:i + 2].lower()]:
            i, j = i + 2, j + 1
        elif old[i] == new[j]:
            i, j = i + 1, j + 1
        else:
            return None
        m[i] = j
    return m if i == len(old) and j == len(new) else None


old_q, new_q = rows(B / "latin_okina.jsonl"), rows(B / "new2026.jsonl")
texts = [(" ".join(o[f] for f in FIELDS).split(), " ".join(n[f] for f in FIELDS).split()) for o, n in zip(old_q, new_q)]
ok = np.array([len(a) == len(b) for a, b in texts])


def features(tok):
    cache, X = {}, np.zeros((len(texts), 3))
    for q, (ow, nw) in enumerate(texts):
        if not ok[q]:
            continue
        for a, b in zip(ow, nw):
            a, b = a.strip(PUNCT), b.strip(PUNCT)
            if a == b or not a or not b:
                continue
            if (a, b) not in cache:
                m, bo, bn = align(a, b), boundaries(a, tok), boundaries(b, tok)
                cache[(a, b)] = 2 if m is None or bo is None or bn is None else int({m.get(p, "in-digraph") for p in bo} != bn)
            X[q, cache[(a, b)]] += 1
        X[q] *= 100 / len(ow)
    return X                                                  # columns: same cuts, different cuts, could not compare


def gold_lp(r):
    lp = np.array(r["logprobs"])
    return lp[r["gold"] - 1] - np.log(np.exp(lp).sum())


def fit(X, y, groups=None, n_boot=2000):
    """OLS with intercept; returns coefficients for the columns of X and bootstrap 95% intervals (also for col1 − col0)."""
    def solve(idx):
        A = np.column_stack([np.ones(len(idx)), X[idx]])
        b = np.linalg.lstsq(A, y[idx], rcond=None)[0][1:]
        return np.append(b, b[1] - b[0])
    n = len(y) if groups is None else groups.max() + 1
    members = None if groups is None else [np.flatnonzero(groups == g) for g in range(n)]
    rng, boots = np.random.default_rng(0), []
    for _ in range(n_boot):
        pick = rng.integers(0, n, n)
        boots.append(solve(pick if groups is None else np.concatenate([members[g] for g in pick])))
    lo, hi = np.percentile(boots, [2.5, 97.5], axis=0)
    return solve(np.arange(len(y))), lo, hi


def cell(b, lo, hi, k):
    return f"{b[k]:+.3f} [{lo[k]:+.3f}, {hi[k]:+.3f}]"


from transformers import AutoTokenizer  # noqa: E402  (Llama 3.1, Qwen 3 and Gemma 3 12B use the tokenizer of their family)

L = ["# Different cuts or unfamiliar spelling? Per-question analysis of the Belebele loss", "",
     "Every word the reform changes is new to the model. Some of these words are also cut into tokens at different places than",
     "in the old spelling; the rest keep the same cuts. If changed cuts were the cause of the accuracy loss, the first kind",
     "should hurt more than the second.", "",
     "For each of the 900 questions: y = change in the log-probability of the correct answer (new alphabet − official Latin).",
     "x = number of changed words per 100 words of the prompt text, counted separately for words with the same cuts and words",
     "with different cuts. Least squares, 95% intervals from resampling questions. A negative slope means: each extra such",
     "word per 100 words lowers the log-probability of the correct answer by that much.", "",
     "| model | changed words per 100, same cuts | different cuts | slope, same cuts | slope, different cuts | difference (different − same) |",
     "|:--|--:|--:|:--|:--|:--|"]
allX, ally, allg, res = [], [], [], {}
for name, run, repo in RUNS:
    try:
        tok = AutoTokenizer.from_pretrained(repo)
    except Exception as ex:
        print(f"SKIPPED {name}: {type(ex).__name__}: {str(ex)[:100]}", flush=True)
        continue
    X = features(tok)
    o, n = rows(R / "results/rq2" / run / "latin_okina.jsonl"), rows(R / "results/rq2" / run / "new2026.jsonl")
    assert len(o) == len(n) == len(texts)
    y = np.array([gold_lp(b) - gold_lp(a) for a, b in zip(o, n)])
    use = ok & (X[:, 2] == 0)
    b, lo, hi = fit(X[use, :2], y[use])
    res[name] = {"n": int(use.sum()), "mean_same": X[use, 0].mean(), "mean_diff": X[use, 1].mean(), "slopes": b.tolist(),
                 "lo": lo.tolist(), "hi": hi.tolist(), "mean_y": y[use].mean()}
    L.append(f"| {name} | {X[use, 0].mean():.1f} | {X[use, 1].mean():.1f} | {cell(b, lo, hi, 0)} | {cell(b, lo, hi, 1)} | {cell(b, lo, hi, 2)} |")
    print(L[-1], flush=True)
    allX.append(X[use, :2] - X[use, :2].mean(0)); ally.append(y[use] - y[use].mean()); allg.append(np.flatnonzero(use))
if allX:
    b, lo, hi = fit(np.vstack(allX), np.concatenate(ally), groups=np.concatenate(allg))
    res["pooled"] = {"slopes": b.tolist(), "lo": lo.tolist(), "hi": hi.tolist()}
    L.append(f"| **All runs pooled** (each run centred; whole questions resampled) | | | {cell(b, lo, hi, 0)} | {cell(b, lo, hi, 1)} | {cell(b, lo, hi, 2)} |")
    print(L[-1], flush=True)
L += ["", "Limits: this is a correlation across questions, not an intervention. Words are tokenized one at a time, not in their",
      "sentence. Questions with a word that could not be compared are left out."]
(OUT / "mechanism.md").write_text("\n".join(L) + "\n", encoding="utf-8")
(OUT / "mechanism.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
