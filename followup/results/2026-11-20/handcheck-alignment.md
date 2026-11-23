# Alignment on the reviewed hand-check sample (provisional gold: annotated by Claude, reviewed by Bilolbek)

199 words (1 skipped). Inflection = '-' borders only; all = '-' and '+' borders. F1 of token cuts against gold borders; new − old with a 95% interval from resampling words.

## How good were the segmenter's proposals?

| words | inflectional borders exactly right | proposal F1 vs inflectional gold |
|:--|--:|--:|
| UniMorph (100) | 100 | 100.0 |
| FLORES (99) | 33 | 64.1 |

## FLORES words (running text) (99 words)

| tokenizer | F1 inflection, old | new | new − old [95%] | F1 all borders, old | new | new − old [95%] |
|:--|--:|--:|:--|--:|--:|:--|
| My BPE, 400M chars | 31.1 | 31.3 | +0.2 [+0.0, +0.6] | 33.7 | 33.1 | -0.6 [-2.0, +0.0] |
| My BPE, 4.4B chars | 30.7 | 31.8 | +1.1 [+0.0, +3.3] | 33.5 | 33.5 | +0.0 [-1.9, +1.9] |
| Gemma 3 | 25.7 | 28.0 | +2.3 [-0.7, +5.3] | 40.2 | 37.7 | -2.5 [-7.6, +2.4] |
| Qwen 2.5 | 21.4 | 24.1 | +2.6 [+0.9, +4.6] | 39.1 | 32.5 | -6.6 [-11.3, -2.5] |
| Llama 3.x | 22.0 | 25.1 | +3.2 [+1.6, +4.9] | 39.9 | 34.0 | -6.0 [-10.8, -1.7] |
| GPT-4o | 24.8 | 28.9 | +4.1 [+0.3, +8.1] | 39.8 | 37.9 | -1.9 [-7.3, +3.1] |

## All reviewed words (199 words)

| tokenizer | F1 inflection, old | new | new − old [95%] | F1 all borders, old | new | new − old [95%] |
|:--|--:|--:|:--|--:|--:|:--|
| My BPE, 400M chars | 41.2 | 41.0 | -0.3 [-1.7, +0.8] | 43.7 | 43.3 | -0.5 [-1.6, +0.4] |
| My BPE, 4.4B chars | 40.3 | 40.6 | +0.3 [+0.0, +1.0] | 43.0 | 43.0 | +0.0 [-0.6, +0.6] |
| Gemma 3 | 26.7 | 28.6 | +1.9 [+0.3, +3.6] | 35.1 | 35.8 | +0.7 [-1.7, +3.2] |
| Qwen 2.5 | 25.4 | 27.4 | +2.0 [+1.2, +2.9] | 34.9 | 33.6 | -1.3 [-3.3, +0.6] |
| Llama 3.x | 25.0 | 27.4 | +2.4 [+1.6, +3.2] | 34.7 | 33.7 | -1.0 [-3.1, +1.0] |
| GPT-4o | 29.0 | 30.1 | +1.1 [-0.7, +3.0] | 37.2 | 37.0 | -0.2 [-2.7, +2.2] |
