# Morpheme-border alignment with every border as gold (20 Nov, provisional)

Gold: tag-driven segmentation of UniMorph Uzbek (segmenter.md), not yet hand-checked. Precision = share of token cuts that fall on a gold border; recall = share of gold borders that get a cut; F1 combines them. Exact = the token cuts are exactly the gold borders. New − old is the F1 change, 95% interval from resampling lemmas 2,000 times.

## UniMorph forms the reform changes (3694 words, 7713 borders)

| tokenizer | precision old | new | recall old | new | F1 old | new | new − old [95%] | exact old | new |
|:--|--:|--:|--:|--:|--:|--:|:--|--:|--:|
| My BPE, 400M chars | 61.6 | 61.7 | 51.3 | 51.2 | 56.0 | 56.0 | -0.0 [-0.3, +0.4] | 10.1% | 10.1% |
| My BPE, 4.4B chars | 61.6 | 61.3 | 50.5 | 50.5 | 55.5 | 55.3 | -0.2 [-0.4, +0.1] | 9.3% | 9.4% |
| Gemma 3 | 19.4 | 23.8 | 36.3 | 38.4 | 25.3 | 29.4 | +4.1 [+2.9, +5.3] | 0.9% | 1.6% |
| Qwen 2.5 | 19.8 | 23.1 | 40.9 | 41.7 | 26.7 | 29.7 | +3.0 [+2.2, +3.9] | 0.5% | 0.6% |
| Llama 3.x | 19.8 | 23.3 | 40.1 | 40.8 | 26.5 | 29.7 | +3.2 [+2.4, +4.0] | 0.6% | 1.0% |
| GPT-4o | 22.8 | 24.2 | 38.6 | 38.9 | 28.7 | 29.9 | +1.2 [+0.1, +2.3] | 1.4% | 1.6% |

## Nouns only (changed) (69 words, 152 borders)

| tokenizer | precision old | new | recall old | new | F1 old | new | new − old [95%] | exact old | new |
|:--|--:|--:|--:|--:|--:|--:|:--|--:|--:|
| My BPE, 400M chars | 23.0 | 22.2 | 30.9 | 29.6 | 26.4 | 25.4 | -1.1 [-1.1, -1.1] | 0.0% | 0.0% |
| My BPE, 4.4B chars | 22.3 | 22.3 | 29.6 | 29.6 | 25.4 | 25.4 | +0.0 [+0.0, +0.0] | 0.0% | 0.0% |
| Gemma 3 | 29.4 | 21.5 | 36.2 | 36.2 | 32.4 | 27.0 | -5.5 [-5.5, -5.5] | 0.0% | 0.0% |
| Qwen 2.5 | 18.8 | 18.8 | 35.5 | 35.5 | 24.5 | 24.5 | +0.0 [+0.0, +0.0] | 0.0% | 0.0% |
| Llama 3.x | 19.1 | 19.1 | 35.5 | 35.5 | 24.9 | 24.9 | +0.0 [+0.0, +0.0] | 0.0% | 0.0% |
| GPT-4o | 29.3 | 21.4 | 36.2 | 36.2 | 32.4 | 26.9 | -5.5 [-5.5, -5.5] | 0.0% | 0.0% |

## Verbs only (changed) (3625 words, 7561 borders)

| tokenizer | precision old | new | recall old | new | F1 old | new | new − old [95%] | exact old | new |
|:--|--:|--:|--:|--:|--:|--:|:--|--:|--:|
| My BPE, 400M chars | 62.9 | 63.0 | 51.7 | 51.6 | 56.7 | 56.8 | +0.0 [-0.3, +0.4] | 10.3% | 10.3% |
| My BPE, 4.4B chars | 62.9 | 62.5 | 50.9 | 50.9 | 56.3 | 56.1 | -0.2 [-0.4, +0.1] | 9.5% | 9.5% |
| Gemma 3 | 19.3 | 23.8 | 36.3 | 38.5 | 25.2 | 29.4 | +4.2 [+3.1, +5.4] | 1.0% | 1.7% |
| Qwen 2.5 | 19.8 | 23.2 | 41.1 | 41.9 | 26.7 | 29.8 | +3.1 [+2.3, +4.0] | 0.5% | 0.6% |
| Llama 3.x | 19.8 | 23.4 | 40.2 | 40.9 | 26.5 | 29.8 | +3.3 [+2.5, +4.1] | 0.7% | 1.0% |
| GPT-4o | 22.7 | 24.3 | 38.6 | 39.0 | 28.6 | 29.9 | +1.3 [+0.2, +2.4] | 1.4% | 1.6% |
