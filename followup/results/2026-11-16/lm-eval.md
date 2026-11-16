# Per-word surprisal of the from-scratch models, old vs new spelling

Models: the first paper's 98M-parameter GPT-2 models (3 seeds each, 200M characters, one epoch), plus models trained on a
half-old, half-new mix of the same documents. Validation text: 1066 documents, 498,990 words;
the reform changes 26.2% of the words. Values are means over seeds, with the lowest and highest seed in brackets.
Lower is better.

## 1. Bits per word, character and byte

A word is the same unit in both spellings. Characters and bytes are not: the new text has -3.81% characters and -1.24% UTF-8 bytes.

| model trained on | tested on | bits per word | bits per character | bits per byte |
|:--|:--|--:|--:|--:|
| old, own vocabulary | old | 12.113 (11.977–12.310) | 1.494 (1.477–1.518) | 1.455 (1.439–1.478) |
| new, own vocabulary | new | 12.009 (11.972–12.043) | 1.540 (1.535–1.544) | 1.461 (1.456–1.465) |
| old, shared vocabulary | old | 11.963 (11.858–12.160) | 1.476 (1.463–1.500) | 1.437 (1.424–1.461) |
| new, shared vocabulary | new | 12.085 (11.959–12.254) | 1.550 (1.533–1.571) | 1.470 (1.454–1.490) |

## 2. Words the reform changes vs words it leaves alone

Bits per word, each model on its own spelling. "new − old" is the paired difference on the same words, with a 95% interval
from resampling documents (seeds averaged first), then the three per-seed differences.

| vocabulary | words | old model | new model | new − old [95%] | per seed |
|:--|:--|--:|--:|:--|:--|
| own per spelling | changed by the reform | 10.953 (10.830–11.131) | 10.869 (10.838–10.897) | -0.083 [-0.092, -0.075] | -0.059, -0.234, +0.042 |
| own per spelling | unchanged | 12.511 (12.370–12.713) | 12.399 (12.360–12.435) | -0.112 [-0.120, -0.104] | -0.090, -0.277, +0.032 |
| shared | changed by the reform | 10.879 (10.783–11.053) | 11.002 (10.888–11.153) | +0.123 [+0.114, +0.133] | +0.165, +0.370, -0.166 |
| shared | unchanged | 12.333 (12.224–12.538) | 12.455 (12.324–12.630) | +0.120 [+0.112, +0.128] | +0.171, +0.404, -0.214 |

## 3. Trained on one spelling, tested on the other (shared vocabulary)

| model trained on | tested on | bits per word, all | changed words | unchanged words |
|:--|:--|--:|--:|--:|
| old | old | 11.953 (11.847–12.149) | 10.879 (10.783–11.053) | 12.333 (12.224–12.538) |
| old | new | 18.743 (18.571–18.991) | 33.680 (33.406–34.073) | 13.451 (13.315–13.647) |
| new | new | 12.075 (11.948–12.243) | 11.002 (10.888–11.153) | 12.455 (12.324–12.630) |
| new | old | 16.681 (16.597–16.791) | 25.414 (25.314–25.507) | 13.586 (13.508–13.702) |
| half old, half new | old | 12.353 (12.349–12.355) | 11.441 (11.436–11.450) | 12.677 (12.673–12.680) |
| half old, half new | new | 12.371 (12.369–12.373) | 11.468 (11.465–11.473) | 12.691 (12.689–12.694) |

## 4. Cost of training on mixed spelling (seeds [42, 43, 44])

Paired difference in bits per word, mixed model minus the model trained on that spelling only.

| tested on | words | mixed − single-spelling [95%] | per seed |
|:--|:--|:--|:--|
| old | all | +0.401 [+0.392, +0.408] | +0.488, +0.508, +0.206 |
| old | changed by the reform | +0.563 [+0.551, +0.576] | +0.636, +0.667, +0.385 |
| old | unchanged | +0.343 [+0.333, +0.353] | +0.435, +0.452, +0.143 |
| new | all | +0.297 [+0.291, +0.303] | +0.337, +0.129, +0.424 |
| new | changed by the reform | +0.466 [+0.455, +0.478] | +0.502, +0.320, +0.577 |
| new | unchanged | +0.237 [+0.230, +0.243] | +0.279, +0.062, +0.370 |
