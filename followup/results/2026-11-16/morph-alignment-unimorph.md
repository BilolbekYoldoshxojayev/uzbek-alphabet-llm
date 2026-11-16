# Do token cuts fall on the stem border? UniMorph gold, with significance tests

Gold 1: UniMorph Uzbek (15 noun and about 430 verb paradigms). The stem is the lemma (verbs: the lemma without -moq),
so the border between stem and suffixes is exact. Only one-word forms are used.
Words: 9442; of these 3695 contain a letter that changes. Skipped: {'multiword': 27449, 'stem_not_prefix': 1, 'no_suffix': 104, 'two_stems': 3, 'irregular_conversion': 5}.
Gold 2: the 12 Nov set (FLORES words, stem from UzMorphAnalyser), repeated with the same tests.

- **recall** = share of words with a cut exactly at the stem border (called "border hit" on 12 Nov).
- **precision** = share of all cuts that are at the stem border. **F1** combines the two.
- **stem whole + hit** = cut at the border and no cut inside the stem.
- **new − old** = change in recall, in points, with a 95% interval from resampling whole stems (2,000 times).
- **p** = exact McNemar test on recall, word by word. It treats words as independent, which they are not
  (many forms share a stem), so trust the interval more.

## UniMorph forms that change in the new alphabet (3695 words)

| tokenizer | recall old | new | new − old [95%] | p | precision old | new | F1 old | new | stem whole + hit old | new | cuts per word old | new |
|:--|--:|--:|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Scratch 400M | 63.8% | 63.2% | -0.5 [-1.1, -0.0] | 0.000821 | 36.7% | 36.5% | 46.6 | 46.3 | 39.0% | 39.5% | 1.74 | 1.73 |
| Scratch 4.4B | 62.6% | 62.8% | +0.2 [-0.2, +0.8] | 0.134 | 36.6% | 36.5% | 46.2 | 46.2 | 38.5% | 38.5% | 1.71 | 1.72 |
| Gemma 3 | 43.0% | 47.1% | +4.1 [+1.9, +6.7] | 3.36e-21 | 11.0% | 14.0% | 17.5 | 21.5 | 4.1% | 6.3% | 3.91 | 3.38 |
| Qwen 2.5 | 46.4% | 48.1% | +1.7 [+0.4, +3.2] | 9.33e-12 | 10.8% | 12.7% | 17.5 | 20.2 | 2.3% | 3.1% | 4.32 | 3.78 |
| Llama 3.x | 45.8% | 47.3% | +1.4 [+0.1, +3.0] | 9.44e-08 | 10.8% | 12.9% | 17.5 | 20.3 | 2.7% | 5.7% | 4.24 | 3.65 |
| GPT-4o (o200k) | 39.4% | 40.1% | +0.7 [-1.7, +3.1] | 0.118 | 11.2% | 11.9% | 17.4 | 18.4 | 5.2% | 5.3% | 3.53 | 3.36 |

## All UniMorph forms (9442 words)

| tokenizer | recall old | new | new − old [95%] | p | precision old | new | F1 old | new | stem whole + hit old | new | cuts per word old | new |
|:--|--:|--:|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Scratch 400M | 58.2% | 58.0% | -0.2 [-0.5, +0.0] | 0.00191 | 33.3% | 33.3% | 42.4 | 42.3 | 34.6% | 34.7% | 1.75 | 1.74 |
| Scratch 4.4B | 57.6% | 57.7% | +0.0 [-0.2, +0.3] | 0.572 | 33.6% | 33.6% | 42.5 | 42.5 | 34.8% | 34.9% | 1.72 | 1.72 |
| Gemma 3 | 36.4% | 38.0% | +1.6 [+0.7, +2.6] | 3.36e-21 | 11.0% | 12.3% | 16.9 | 18.5 | 10.5% | 11.4% | 3.31 | 3.10 |
| Qwen 2.5 | 38.9% | 39.5% | +0.7 [+0.2, +1.3] | 9.33e-12 | 10.5% | 11.4% | 16.6 | 17.7 | 7.1% | 7.4% | 3.69 | 3.48 |
| Llama 3.x | 38.5% | 39.0% | +0.6 [+0.1, +1.2] | 9.44e-08 | 10.7% | 11.6% | 16.8 | 17.9 | 8.6% | 9.8% | 3.58 | 3.35 |
| GPT-4o (o200k) | 34.8% | 35.1% | +0.3 [-0.7, +1.2] | 0.118 | 11.2% | 11.6% | 17.0 | 17.4 | 11.3% | 11.4% | 3.10 | 3.04 |

## The changing UniMorph forms again, but gold from UzMorphAnalyser (3649 words)

| tokenizer | recall old | new | new − old [95%] | p | precision old | new | F1 old | new | stem whole + hit old | new | cuts per word old | new |
|:--|--:|--:|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Scratch 400M | 55.6% | 55.2% | -0.4 [-0.9, -0.0] | 0.00522 | 31.9% | 31.8% | 40.6 | 40.3 | 29.3% | 29.5% | 1.74 | 1.74 |
| Scratch 4.4B | 55.0% | 55.2% | +0.2 [-0.2, +0.6] | 0.238 | 32.1% | 32.0% | 40.5 | 40.5 | 29.0% | 29.1% | 1.72 | 1.72 |
| Gemma 3 | 43.6% | 47.4% | +3.7 [+1.5, +6.1] | 1.79e-17 | 11.1% | 14.0% | 17.7 | 21.6 | 4.7% | 6.6% | 3.93 | 3.39 |
| Qwen 2.5 | 45.6% | 48.0% | +2.4 [+0.8, +4.2] | 1.46e-14 | 10.5% | 12.7% | 17.1 | 20.0 | 2.7% | 3.9% | 4.34 | 3.79 |
| Llama 3.x | 45.1% | 46.4% | +1.3 [-0.5, +3.1] | 0.000162 | 10.6% | 12.7% | 17.2 | 19.9 | 3.3% | 5.5% | 4.26 | 3.66 |
| GPT-4o (o200k) | 40.8% | 42.2% | +1.4 [-0.7, +3.5] | 0.00233 | 11.5% | 12.5% | 18.0 | 19.3 | 6.4% | 6.0% | 3.55 | 3.37 |

## FLORES words, gold from UzMorphAnalyser (the 12 Nov set) (1813 words)

| tokenizer | recall old | new | new − old [95%] | p | precision old | new | F1 old | new | stem whole + hit old | new | cuts per word old | new |
|:--|--:|--:|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Scratch 400M | 26.2% | 26.1% | -0.1 [-0.5, +0.3] | 0.774 | 33.7% | 33.3% | 29.5 | 29.2 | 21.3% | 21.2% | 0.78 | 0.78 |
| Scratch 4.4B | 25.1% | 25.3% | +0.2 [-0.1, +0.5] | 0.453 | 33.5% | 33.7% | 28.7 | 28.9 | 20.5% | 20.6% | 0.75 | 0.75 |
| Gemma 3 | 46.5% | 45.2% | -1.3 [-4.5, +1.5] | 0.187 | 16.0% | 16.5% | 23.8 | 24.2 | 10.9% | 11.7% | 2.91 | 2.74 |
| Qwen 2.5 | 50.8% | 45.7% | -5.1 [-8.3, -2.1] | 5.9e-07 | 14.5% | 14.5% | 22.6 | 22.0 | 5.8% | 7.8% | 3.49 | 3.15 |
| Llama 3.x | 50.5% | 44.0% | -6.5 [-9.8, -3.5] | 3.71e-11 | 14.7% | 14.5% | 22.8 | 21.8 | 6.7% | 9.4% | 3.42 | 3.03 |
| GPT-4o (o200k) | 47.9% | 46.5% | -1.4 [-4.4, +1.3] | 0.165 | 19.1% | 17.9% | 27.3 | 25.8 | 13.5% | 12.9% | 2.51 | 2.60 |

## How good was the 12 Nov gold?

UzMorphAnalyser's stem compared with the UniMorph stem on the 9442 UniMorph words:

| analyser stem is | words | share |
|:--|--:|--:|
| same | 6980 | 73.9% |
| analyser shorter | 987 | 10.5% |
| analyser longer | 1475 | 15.6% |
| other | 0 | 0.0% |

Only 56 of the 1813 FLORES words are also UniMorph forms; the two golds give the same stem for 39 of them.

