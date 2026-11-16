# Kazakh, first look: Cyrillic vs the 2021 Latin alphabet

Kazakh's change is a change of script (Cyrillic to Latin), not of four letters as in Uzbek. Text: FLORES-200 devtest,
1,012 sentences, transliterated letter by letter with the April 2021 alphabet. The spelling rules are not final, so this
is an approximation; see kazakh-sample.md for example sentences.

Characters: 135,437 Cyrillic, 136,240 Latin (+0.6%). UTF-8 bytes: 250,014 and 151,441 (-39.4%).

| tokenizer | tokens, Cyrillic | tokens, Latin 2021 | change | tokens per character, Cyrillic | Latin |
|:--|--:|--:|--:|--:|--:|
| GPT-4o (o200k) | 42,609 | 54,725 | +28.4% | 0.315 | 0.402 |
| GPT-4 (cl100k) | 102,824 | 62,621 | -39.1% | 0.759 | 0.460 |
| Llama 3.x | 83,839 | 59,375 | -29.2% | 0.619 | 0.436 |
| Qwen 2.5 / Qwen 3 | 83,173 | 60,691 | -27.0% | 0.614 | 0.445 |
| Gemma 3 | 55,263 | 56,262 | +1.8% | 0.408 | 0.413 |
| Mistral Nemo | 57,049 | 58,387 | +2.3% | 0.421 | 0.429 |
| DeepSeek V3 | 71,817 | 62,168 | -13.4% | 0.530 | 0.456 |

For comparison, the first paper found that Uzbek in Cyrillic needs 10% to 56% more tokens than Uzbek in Latin.
