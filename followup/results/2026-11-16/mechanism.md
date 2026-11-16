# Different cuts or unfamiliar spelling? Per-question analysis of the Belebele loss

Every word the reform changes is new to the model. Some of these words are also cut into tokens at different places than
in the old spelling; the rest keep the same cuts. If changed cuts were the cause of the accuracy loss, the first kind
should hurt more than the second.

For each of the 900 questions: y = change in the log-probability of the correct answer (new alphabet − official Latin).
x = number of changed words per 100 words of the prompt text, counted separately for words with the same cuts and words
with different cuts. Least squares, 95% intervals from resampling questions. A negative slope means: each extra such
word per 100 words lowers the log-probability of the correct answer by that much.

| model | changed words per 100, same cuts | different cuts | slope, same cuts | slope, different cuts | difference (different − same) |
|:--|--:|--:|:--|:--|:--|
| Gemma 3 4B (bf16) | 5.4 | 22.0 | -0.030 [-0.083, +0.019] | -0.010 [-0.034, +0.015] | +0.020 [-0.036, +0.078] |
| Gemma 3 4B (4-bit) | 5.4 | 22.0 | -0.024 [-0.074, +0.023] | -0.004 [-0.030, +0.019] | +0.019 [-0.030, +0.074] |
| Qwen 2.5 7B | 5.0 | 22.5 | -0.009 [-0.036, +0.020] | -0.003 [-0.016, +0.011] | +0.006 [-0.023, +0.035] |
| Llama 3.1 8B | 6.3 | 21.2 | -0.000 [-0.018, +0.018] | -0.001 [-0.010, +0.008] | -0.000 [-0.021, +0.021] |
| Qwen 3 8B | 5.0 | 22.5 | +0.009 [-0.008, +0.027] | -0.002 [-0.009, +0.005] | -0.011 [-0.029, +0.007] |
| Gemma 3 12B | 5.4 | 22.0 | +0.009 [-0.023, +0.039] | -0.016 [-0.034, -0.001] | -0.025 [-0.064, +0.013] |
| Mistral Nemo 12B | 8.0 | 19.4 | -0.017 [-0.032, -0.002] | -0.004 [-0.014, +0.004] | +0.013 [-0.005, +0.031] |
| **All runs pooled** (each run centred; whole questions resampled) | | | -0.009 [-0.023, +0.004] | -0.006 [-0.014, +0.001] | +0.003 [-0.011, +0.019] |

Limits: this is a correlation across questions, not an intervention. Words are tokenized one at a time, not in their
sentence. Questions with a word that could not be compared are left out.
