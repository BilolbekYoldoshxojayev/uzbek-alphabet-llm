# Uzbek alphabet reform and LLMs: follow-up results, 16 November 2026

Bilolbek Yo'ldoshxo'jayev. Code: `followup/scripts/` in [github.com/BilolbekYoldoshxojayev/uzbek-alphabet-llm](https://github.com/BilolbekYoldoshxojayev/uzbek-alphabet-llm). These results come after the first paper and are not in it. Every experiment ran once unless seeds are named.

"Old" is the 1995 Latin spelling (oʻ gʻ sh ch). "New" is the 2026 alphabet (ö ğ ş ç), made from the same text by my converter. "My tokenizers" are 16k BPE tokenizers trained on Uzbek text, one per spelling.

## Summary

- **Stem borders, UniMorph gold.** For tokenizers trained on Uzbek, the spelling does not change how often a token cut falls on the stem border (recall about 63% in both spellings, F1 about 46). For pretrained tokenizers the direction depends on the word list, so I make no claim.
- **Rényi efficiency.** The same for my tokenizers (0.516 old, 0.516 new). Higher with the new alphabet for Gemma, Qwen and Llama, although these models lose accuracy on it. So this measure does not see the loss.
- **Bits per byte.** Old and new models need the same number of bits per byte (1.455 and 1.461). Bits per character look worse for the new alphabet only because it has 3.8% fewer characters.
- **Where the bits go.** A model trained on the new alphabet is not better or worse on the words the reform changes than on the words it leaves alone. The small old/new differences move with the random seed.
- **Reading the other spelling.** A model trained on one spelling and tested on the other needs 2.3 to 3.1 times more bits on the changed words. The loss is not symmetric: old-trained models handle new text worse than new-trained models handle old text.
- **Mixed training.** A model trained on the same documents, half in each spelling, reads both spellings almost equally well. It pays 0.3 to 0.4 bits per word (about 3%) against a model trained on one spelling only, far less than the 4.7 to 6.7 bits a single-spelling model pays on the other spelling.
- **Cuts or unfamiliar spelling?** Across Belebele questions, changed words whose token cuts differ do not hurt more than changed words whose cuts stay the same. This is a correlation and the effect sizes are small.
- **Kazakh, first look.** Moving Kazakh from Cyrillic to the 2021 Latin alphabet changes token counts by −39% to +28% depending on the tokenizer. For Uzbek the reform changed them by −3% to +1%.

## 1. Stem-border alignment with UniMorph as gold

Question: do token cuts fall between stem and suffixes, and does the spelling change that?

Gold: UniMorph Uzbek (15 noun and about 430 verb paradigms). The stem is the lemma (for verbs, the lemma without -moq), so the border is exact. I used the 9,442 one-word forms; 3,695 of them contain a letter that the reform changes. UniMorph gives lemma and form, not a segmentation, so only the stem border is tested, not the borders between suffixes.

- **Recall**: share of words with a cut exactly at the stem border.
- **Precision**: share of all cuts that are at the stem border.
- **New − old**: change in recall in points, with a 95% interval from resampling whole stems 2,000 times. Forms of one stem are not independent, so this interval is the right test; the word-by-word McNemar test is in the full table.

### UniMorph forms that change in the new alphabet (3,695 words)

| tokenizer | recall old | recall new | new − old [95%] | precision old | new | F1 old | new | cuts per word old | new |
|:--|--:|--:|:--|--:|--:|--:|--:|--:|--:|
| My BPE, 400M characters | 63.8% | 63.2% | −0.5 [−1.1, −0.0] | 36.7% | 36.5% | 46.6 | 46.3 | 1.74 | 1.73 |
| My BPE, 4.4B characters | 62.6% | 62.8% | +0.2 [−0.2, +0.8] | 36.6% | 36.5% | 46.2 | 46.2 | 1.71 | 1.72 |
| Gemma 3 | 43.0% | 47.1% | +4.1 [+1.9, +6.7] | 11.0% | 14.0% | 17.5 | 21.5 | 3.91 | 3.38 |
| Qwen 2.5 | 46.4% | 48.1% | +1.7 [+0.4, +3.2] | 10.8% | 12.7% | 17.5 | 20.2 | 4.32 | 3.78 |
| Llama 3.x | 45.8% | 47.3% | +1.4 [+0.1, +3.0] | 10.8% | 12.9% | 17.5 | 20.3 | 4.24 | 3.65 |
| GPT-4o (o200k) | 39.4% | 40.1% | +0.7 [−1.7, +3.1] | 11.2% | 11.9% | 17.4 | 18.4 | 3.53 | 3.36 |

### The 12 Nov word list again, now with tests (1,813 FLORES words, gold from UzMorphAnalyser)

| tokenizer | recall old | recall new | new − old [95%] | F1 old | new |
|:--|--:|--:|:--|--:|--:|
| My BPE, 400M characters | 26.2% | 26.1% | −0.1 [−0.5, +0.3] | 29.5 | 29.2 |
| My BPE, 4.4B characters | 25.1% | 25.3% | +0.2 [−0.1, +0.5] | 28.7 | 28.9 |
| Gemma 3 | 46.5% | 45.2% | −1.3 [−4.5, +1.5] | 23.8 | 24.2 |
| Qwen 2.5 | 50.8% | 45.7% | −5.1 [−8.3, −2.1] | 22.6 | 22.0 |
| Llama 3.x | 50.5% | 44.0% | −6.5 [−9.8, −3.5] | 22.8 | 21.8 |
| GPT-4o (o200k) | 47.9% | 46.5% | −1.4 [−4.4, +1.3] | 27.3 | 25.8 |

What this shows:

- My tokenizers: no difference in either word list. The largest change is half a point.
- Pretrained tokenizers: slightly better with the new alphabet on UniMorph forms, worse on FLORES words. I repeated the UniMorph forms with UzMorphAnalyser stems as gold and the sign stayed positive (+1.3 to +3.7), so the disagreement comes from the words, not from the gold. UniMorph is mostly verb paradigms; FLORES words come from running text.
- UzMorphAnalyser gives the same stem as UniMorph for 73.9% of the 9,442 words (shorter for 10.5%, longer for 15.6%). On 12 Nov I estimated about 10% noise from a sample of 41; that was too low. Part of the gap may be a different idea of the stem (UniMorph keeps derivational suffixes in the lemma) and not an error.
- Recall is higher on UniMorph (63%) than on FLORES (26%) for my tokenizers. One reason: 38% of the FLORES words are a single token and cannot be cut at all.

Full tables: `morph-alignment-unimorph.md`.

## 2. Rényi efficiency

Rényi efficiency (Zouhar et al. 2023, alpha = 2.5) is the Rényi entropy of the token distribution divided by the log of the vocabulary size. Higher means the vocabulary is used more evenly. Text: the validation text of the experiment corpus, 20,731 lines, the same documents in both spellings.

| tokenizer | tokens, new vs old | Rényi efficiency old | new |
|:--|--:|--:|--:|
| My BPE 400M, one vocabulary per spelling | +0.24% | 0.5156 | 0.5160 |
| My BPE 400M, one shared vocabulary | +0.08% | 0.5194 | 0.5195 |
| My BPE 4.4B, one vocabulary per spelling | +0.22% | 0.5189 | 0.5193 |
| Gemma 3 | −1.58% | 0.3989 | 0.4230 |
| Qwen 2.5 | −3.52% | 0.4192 | 0.4378 |
| Llama 3.x | −6.84% | 0.4037 | 0.4457 |
| GPT-4o (o200k) | +0.88% | 0.4378 | 0.4377 |

For tokenizers trained on Uzbek the two spellings are equal. For three pretrained tokenizers the new alphabet scores higher, yet the same models lose 3 to 10 accuracy points on new-alphabet text. Rényi efficiency describes the token distribution, not what a model has already learned, so it cannot show this loss. The pretrained values are low because most of those vocabularies is for other languages; compare old with new, not rows with each other.

## 3. Bits per word, character and byte

The first paper's from-scratch models (98M parameters, 200M characters, 3 seeds), re-evaluated. Mean over seeds, lowest and highest seed in brackets. Lower is better.

| model trained and tested on | bits per word | bits per character | bits per byte |
|:--|--:|--:|--:|
| old, own vocabulary | 12.11 (11.98–12.31) | 1.494 (1.477–1.518) | 1.455 (1.439–1.478) |
| new, own vocabulary | 12.01 (11.97–12.04) | 1.540 (1.535–1.544) | 1.461 (1.456–1.465) |
| old, shared vocabulary | 11.96 (11.86–12.16) | 1.476 (1.463–1.500) | 1.437 (1.424–1.461) |
| new, shared vocabulary | 12.09 (11.96–12.25) | 1.550 (1.533–1.571) | 1.470 (1.454–1.490) |

The new text has 3.81% fewer characters and 1.24% fewer UTF-8 bytes for the same words. Per word and per byte the seed ranges overlap. Per character the new alphabet looks worse in every seed, but only because the same information is spread over fewer characters. For this reform, bits per word (or per byte) is the fair unit and bits per character is not.

## 4. Words the reform changes vs words it leaves alone

The reform changes 26.2% of the 498,990 validation words. For every word I summed the bits each model needs for it, then compared the old-trained and the new-trained model word by word.

| vocabulary | words | old model, bits per word | new model | new − old, per seed (42, 43, 44) |
|:--|:--|--:|--:|:--|
| own per spelling | changed by the reform | 10.95 | 10.87 | −0.06, −0.23, +0.04 |
| own per spelling | unchanged | 12.51 | 12.40 | −0.09, −0.28, +0.03 |
| shared | changed by the reform | 10.88 | 11.00 | +0.17, +0.37, −0.17 |
| shared | unchanged | 12.33 | 12.46 | +0.17, +0.40, −0.21 |

In every seed the difference on changed words is about the same as on unchanged words. So the new letters do not make the changed words easier or harder to predict: whatever differs between two runs differs for all words, and its sign follows the seed.

## 5. Trained on one spelling, tested on the other

Shared vocabulary, so every model can read both spellings. Bits per word, mean of 3 seeds.

| model trained on | tested on | all words | changed words | unchanged words |
|:--|:--|--:|--:|--:|
| old | old | 11.95 | 10.88 | 12.33 |
| old | new | 18.74 | 33.68 | 13.45 |
| new | new | 12.08 | 11.00 | 12.46 |
| new | old | 16.68 | 25.41 | 13.59 |
| half old, half new | old | 12.35 | 11.44 | 12.68 |
| half old, half new | new | 12.37 | 11.47 | 12.69 |

- A model that has never seen the other spelling needs 2.3 to 3.1 times more bits on the changed words. This is the from-scratch version of the accuracy loss in the first paper.
- Unchanged words also get harder (about +1.1 bits), because their context is now unfamiliar.
- The loss is not symmetric. Old-trained models on new text (33.7 bits on changed words) do worse than new-trained models on old text (25.4), and the seed ranges do not overlap. One possible reason: the letters s, h, c, o, g are everywhere in new-alphabet text, while ö, ğ, ş, ç almost never occur in old text. I have not tested this.

## 6. Training on mixed spelling (the transition period)

During the transition, Uzbek text online will be in both spellings. To imitate this, I trained the same 98M model (shared vocabulary, 3 seeds) on the same 200M characters, with each document in the old or the new spelling by a fixed coin flip (26,649 old, 26,592 new). So the model sees every document once, but only half of them in each spelling.

Paired difference in bits per word, mixed model minus the model trained on that spelling only (95% interval from resampling documents):

| tested on | all words | changed words | unchanged words |
|:--|:--|:--|:--|
| old | +0.40 [+0.39, +0.41] | +0.56 [+0.55, +0.58] | +0.34 [+0.33, +0.35] |
| new | +0.30 [+0.29, +0.30] | +0.47 [+0.46, +0.48] | +0.24 [+0.23, +0.24] |

- The mixed model is almost equally good on both spellings (12.35 and 12.37 bits per word), and its three seeds agree closely.
- It pays about 0.3 to 0.4 bits per word, around 3%, for seeing each spelling only half as often. The cost is larger on the changed words (+0.5), where the two spellings compete, than on the unchanged ones.
- This is much less than the cost of not seeing a spelling at all (+4.7 to +6.7 bits on all words against the model trained on that spelling, section 5). For model builders this suggests: during the transition, train on both spellings.

## 7. Different cuts or unfamiliar spelling?

Every word the reform changes is unfamiliar to a pretrained model. Only some of these words are also cut into tokens at different places than before. If the changed cuts caused the accuracy loss, the second kind should hurt more.

For each of the 900 Belebele questions and each of the seven runs of the first paper: y is the change in the log-probability of the correct answer (new alphabet minus official Latin). x is the number of changed words per 100 words of the prompt text, counted separately for words with the same cuts and words with different cuts (on average about 5 and 22). Least squares; 95% intervals from resampling questions.

| model | slope, same cuts | slope, different cuts | difference |
|:--|:--|:--|:--|
| Gemma 3 4B (bf16) | −0.030 [−0.083, +0.019] | −0.010 [−0.034, +0.015] | +0.020 [−0.036, +0.078] |
| Gemma 3 4B (4-bit) | −0.024 [−0.074, +0.023] | −0.004 [−0.030, +0.019] | +0.019 [−0.030, +0.074] |
| Qwen 2.5 7B | −0.009 [−0.036, +0.020] | −0.003 [−0.016, +0.011] | +0.006 [−0.023, +0.035] |
| Llama 3.1 8B | −0.000 [−0.018, +0.018] | −0.001 [−0.010, +0.008] | −0.000 [−0.021, +0.021] |
| Qwen 3 8B | +0.009 [−0.008, +0.027] | −0.002 [−0.009, +0.005] | −0.011 [−0.029, +0.007] |
| Gemma 3 12B | +0.009 [−0.023, +0.039] | −0.016 [−0.034, −0.001] | −0.025 [−0.064, +0.013] |
| Mistral Nemo 12B | −0.017 [−0.032, −0.002] | −0.004 [−0.014, +0.004] | +0.013 [−0.005, +0.031] |
| All runs pooled | −0.009 [−0.023, +0.004] | −0.006 [−0.014, +0.001] | +0.003 [−0.011, +0.019] |

Words with different cuts do not hurt more than words with the same cuts: the pooled difference is +0.003 with an interval that includes zero, and no single run shows a difference. This fits "unfamiliar spelling" better than "different cuts" as the cause, but it is weak evidence: it is a correlation across questions, both slopes are small, and words were tokenized one at a time, not inside their sentence.

## 8. Kazakh, first look

Kazakh's change is a change of script (Cyrillic to Latin), not of four letters. I transliterated FLORES-200 devtest (1,012 sentences) letter by letter with the April 2021 alphabet. The spelling rules are not final, so this is an approximation. The Latin text has almost the same number of characters (+0.6%) and 39.4% fewer UTF-8 bytes.

| tokenizer | tokens, Cyrillic | tokens, Latin 2021 | change |
|:--|--:|--:|--:|
| GPT-4o (o200k) | 42,609 | 54,725 | +28.4% |
| GPT-4 (cl100k) | 102,824 | 62,621 | −39.1% |
| Llama 3.x | 83,839 | 59,375 | −29.2% |
| Qwen 2.5 / Qwen 3 | 83,173 | 60,691 | −27.0% |
| Gemma 3 | 55,263 | 56,262 | +1.8% |
| Mistral Nemo | 57,049 | 58,387 | +2.3% |
| DeepSeek V3 | 71,817 | 62,168 | −13.4% |

For Uzbek the reform moved token counts by −3% to +1%. The Kazakh change moves them by tens of percent, and in opposite directions: the tokenizer that is most compact on Cyrillic Kazakh (GPT-4o) needs more tokens for Latin, and the least compact ones (GPT-4, Llama, Qwen) need fewer. Accuracy was not tested.

## Limits

- All new-alphabet text is machine-converted.
- UniMorph covers verb and noun paradigms, not the words of running text, and gives one border per word.
- From-scratch models are small (98M parameters, 200M characters, 3 seeds).
- The cuts-versus-spelling analysis is a correlation, not an intervention.
- The Kazakh transliteration is my own letter table, not an official converter, and was not checked by a Kazakh speaker.
- Claude (an AI assistant) wrote and ran the code for these experiments at the author's request.
