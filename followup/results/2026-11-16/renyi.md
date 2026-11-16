# Rényi efficiency, old vs new spelling

Rényi efficiency (alpha = 2.5, Zouhar et al. 2023) = Rényi entropy of the token distribution divided by the log of the
vocabulary size. Higher means the vocabulary is used more evenly. Text: the validation text of the experiment corpus
(19,665 lines, the same documents in both spellings). For the pretrained tokenizers the value is low because
most of their vocabulary is for other languages; compare old with new, not rows with each other.

| tokenizer | tokens old | new | change | types used old | new | Rényi eff. old | new | Shannon eff. old | new | bits per token old | new |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Scratch 400M, own vocabulary per spelling | 854,503 | 856,520 | +0.24% | 15,649 | 15,660 | 0.5156 | 0.5160 | 0.8389 | 0.8394 | 11.717 | 11.723 |
| Scratch 400M, one shared vocabulary | 874,669 | 875,346 | +0.08% | 14,088 | 14,458 | 0.5194 | 0.5195 | 0.8327 | 0.8334 | 11.629 | 11.639 |
| Scratch 4.4B, own vocabulary per spelling | 883,133 | 885,076 | +0.22% | 15,666 | 15,655 | 0.5189 | 0.5193 | 0.8288 | 0.8290 | 11.575 | 11.578 |
| Gemma 3 | 1,411,750 | 1,389,410 | -1.58% | 22,844 | 22,852 | 0.3989 | 0.4230 | 0.5561 | 0.5600 | 10.009 | 10.081 |
| Qwen 2.5 | 1,628,497 | 1,571,188 | -3.52% | 17,246 | 17,275 | 0.4192 | 0.4378 | 0.5476 | 0.5563 | 9.424 | 9.574 |
| Llama 3.x | 1,639,641 | 1,527,477 | -6.84% | 18,927 | 19,000 | 0.4037 | 0.4457 | 0.5569 | 0.5747 | 9.449 | 9.752 |
| GPT-4o (o200k) | 1,306,145 | 1,317,664 | +0.88% | 23,027 | 23,072 | 0.4378 | 0.4377 | 0.5889 | 0.5861 | 10.371 | 10.321 |
