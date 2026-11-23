# Follow-up work (after the first paper)

Follow-up to the first study, [uzbek-alphabet-llm](https://github.com/BilolbekYoldoshxojayev/uzbek-alphabet-llm) (this repo). That study found that the 2026 Uzbek Latin reform (oʻ gʻ sh ch → ö ğ ş ç) barely changes token counts, costs current models 3–10 accuracy points, and that the loss disappears once a model has seen new-alphabet text.

This project has two lines of work.

| Line | Goal |
|:--|:--|
| A. Bigger models, Uzbek and Kazakh | Convert a larger Uzbek corpus to the new alphabet so that larger models can be trained on both spellings; add Kazakh. |
| B. Tokenizer evaluation | Measure what token counts miss: morphological alignment with UniMorph gold, Rényi efficiency, bits per byte, TokEval metrics. |

## Layout

```
src/paths.py       where the data and the repo root are
src/uzbek.py       apostrophe cleanup (canon), Uzbek-only filter, the converter (from Research)
scripts/           one script per job, run from the project root
results/           outputs; results/2026-11-12/ holds the first follow-up results
data/              local data, not in git
../private/        call notes, meeting prep, papers: not in git, never public
```

Large data stays in the repo's `data/` (FineWeb-2 raw, the 4.4B-character old/new corpus in `data/train_full`). The converter is the .NET build in `converter/`, called through `src/conditions.py`; it needs `dotnet` 10.

## Setup

Uses the repo's `.venv` (see `requirements.lock.txt`; UzMorphAnalyser added for the alignment script).

## Scripts

| Script | What it does | Output |
|:--|:--|:--|
| `convert_corpus.py INPUT [--filter]` | Converts a .txt/.jsonl/.parquet corpus to the new alphabet, with an aligned old-spelling copy | `data/<name>/old.*`, `new.*`, `build.json` |
| `build_full_tokenizers.py` | Uzbek-only filter over all FineWeb-2 Uzbek, converts it, trains one 16k BPE per spelling | `data/train_full/` |
| `tokenize_by_size.py` | Same BPE on 0.1%, 1%, 10%, 100% of the experiment corpus; pieces of 20 words | `results/tokenization-by-size.md` |
| `compare_full_tokenizers.py` | 400M vs 4.4B tokenizers on 60 words | `results/tokenization-full-data.md` |
| `word_pieces.py` | Old vs new pieces for 60 words in six tokenizers | `results/tokenization-check.md` |
| `stem_alignment.py` | Stem-border alignment on 1,813 FLORES words, gold from UzMorphAnalyser | `results/morph-alignment.md` |
| `stem_alignment_unimorph.py` | The same with UniMorph Uzbek as gold (9,442 forms), boundary precision/recall/F1, McNemar test and bootstrap intervals | `results/2026-11-16/morph-alignment-unimorph.md` |
| `renyi.py` | Rényi efficiency (alpha 2.5) of old and new tokenizations, seven tokenizers | `results/2026-11-16/renyi.md` |
| `lm_eval.py` | Per-word surprisal of the from-scratch models: bits per word, character and byte; changed vs unchanged words; cross-spelling | `results/2026-11-16/lm-eval.md` |
| `train_mixed.py --seed N` | Trains the 98M model on half old, half new documents (transition period) | `results/2026-11-16/mixed/` |
| `mechanism.py` | Per-question regression on the first paper's Belebele outputs: do changed words with different cuts hurt more than changed words with the same cuts? | `results/2026-11-16/mechanism.md` |
| `kazakh_first_look.py` | Kazakh FLORES in Cyrillic vs the 2021 Latin alphabet: token counts | `results/2026-11-16/kazakh-first-look.md` |
| `segment_unimorph.py` | Every morpheme border of the UniMorph forms, from the tags (paradigm prefixes); builds a 200-word hand-check sheet | `results/2026-11-20/unimorph-segments.tsv`, `segmenter.md`, `handcheck-sample.csv` |
| `morph_alignment_full.py` | Alignment with every morpheme border as gold (precision, recall, F1, exact), old vs new | `results/2026-11-20/morph-alignment-full.md` |
| `handcheck_alignment.py` | Alignment on the reviewed 200-word hand check (`handcheck-answers.csv`, `handcheck-guide.md`): inflectional vs all borders | `results/2026-11-20/handcheck-alignment.md` |
| `make_report.py FILE.md` | Turns a results summary into a PDF | next to the input |

Run from the repo root: `.venv/Scripts/python.exe -X utf8 followup/scripts/<name>.py`.

`stem_alignment_unimorph.py` needs `git clone https://github.com/unimorph/uzb data/raw/unimorph/uzb`. `lm_eval.py` and `train_mixed.py` need the first paper's training data and models (`scripts/train_scratch.py`) and a 12 GB GPU.

## Results

- `results/2026-11-12/`: tokenizers on 4.4B characters, first stem-border alignment.
- `results/2026-11-16/`: summary in [REPORT.md](results/2026-11-16/REPORT.md) (also as PDF), with one file per experiment.

## Next steps

1. Convert the larger corpus when it arrives (`convert_corpus.py`), check `build.json` and read a sample before sharing it.
2. TokEval metrics on both spellings (Meister 2026).
3. A hand-annotated sample of morpheme borders for words from running text: UniMorph covers verb and noun paradigms only, and the two word sets disagree for pretrained tokenizers.
4. An intervention to separate "different cuts" from "unfamiliar spelling" (the 16 Nov per-question regression is only a correlation).
5. Kazakh: a real Latin-script corpus or the official converter, then the accuracy experiments (16 Nov has token counts only).

Done on 16 Nov: alignment with UniMorph as gold with significance tests, Rényi efficiency, bits per byte, per-word surprisal, mixed-spelling training.

## Known pitfalls

- `canon` must stay one pass. A two-pass version turned every okina into a tutuq (bug found and fixed on 12 Nov).
- `--filter` drops other scripts and Turkish-style letters, not English written in Latin letters.
- The 4.4B corpus was not checked for overlap with FLORES; use it for tokenizers only, not for accuracy tests.
