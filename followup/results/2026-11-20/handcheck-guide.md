# Hand check of morpheme borders: guide

Sheet: `handcheck-sample.csv` (200 words). Time: about an hour. Fill only the last column.

## 1. What the check is for

The segmenter proposed where each word splits into morphemes. Your answers become the gold standard ("the truth") that the tokenizers are scored against, and they also show how often the segmenter is wrong. So the answers must be correct and, just as important, **consistent**: the same suffix is always split the same way.

## 2. What "right" means

A proposed split is right when all three hold:

1. **No false border.** Every `-` sits exactly where one morpheme ends and the next begins.
   `qoʻngʻi-roq` is wrong: *qoʻngʻiroq* (bell) is one root, *-roq* here is not the comparative suffix.
2. **No missing border.** Every morpheme border in the word is marked.
   `ishla-yotgan` misses the border inside *ishla* = *ish* + *la*.
3. **The right kind of border.** The proposal uses `-` everywhere, but in your answer `-` is only for inflection and `+` is for derivation (section 3). A proposal that splits a derivational suffix with `-` is therefore not right as written.
   `kir-ish-ni` has the correct places, but *-ish* is derivational, so the answer is `kir+ish-ni`.

Write `ok` only when all three hold exactly as proposed. Otherwise write the full correct split.

## 3. The two marks

| Mark | Use for | Examples |
|:--|:--|:--|
| `-` | **Inflection**: a suffix that changes the form of the same word. Plural, possessive, case, tense, aspect, person, negation, participles, converbs, infinitive -moq, and clitics (-mi, -chi as "and you?", -da as "also", -ku, -u/-yu, -dir as "is") | `kitob-lar-imiz-da`, `bor-di-k`, `boʻl-ma-y-di`, `kel-gan`, `oʻqi-b` |
| `+` | **Derivation**: a suffix or prefix that makes a new word (new meaning or new part of speech). Includes verbal nouns, voice (passive, causative, reflexive, reciprocal), and prefixes | `ish+chi`, `bos+ish-ingiz`, `oʻch+ir+il-di`, `be+qaror` |
| `?` | Add at the end when you are not sure | `qoʻngʻiroq?` |
| `skip` | Not Uzbek, a typo, or impossible to decide | |

Rule of thumb: if the suffix could be removed and you would still have **the same dictionary word**, it is `-`. If removing it gives **a different dictionary word**, it is `+`.

## 4. How to write the answer

- Same letters as the word, lowercase, no spaces. When I remove `-`, `+` and `?`, it must give back the word exactly; I check this automatically and send back any row that doesn't.
- A word with no border at all: write the word itself, e.g. `qoʻngʻiroq`.
- Never put a border inside oʻ, gʻ, sh or ch, and keep the tutuq ʼ inside its morpheme (`taʼmin+la`).

## 5. Suffix rules (keep these consistent)

### Nouns

| What | One piece | Example |
|:--|:--|:--|
| Plural | `-lar` | `chumoli-lar` |
| Possessive after a consonant | `-im`, `-ing`, `-i`, `-imiz`, `-ingiz` | `oʻz-ingiz`, `oʻz-i-ning` |
| Possessive after a vowel | `-m`, `-ng`, `-si`, `-miz`, `-ngiz` | `changʻi-si`, `ota-m` |
| Plural + possessive 3rd person | `-lar-i` | `ruchka-lar-i-ni` |
| Cases | `-ning`, `-ni`, `-ga/-ka/-qa`, `-da/-ta`, `-dan/-tan` | `sharoit-lar-da` |
| "until" | `-gacha` (one piece) | `oʻrta-lar-i-gacha` |
| "the one in/at" | `-da+gi` | `uy-da+gi` |

### Verbs

| What | One piece | Example |
|:--|:--|:--|
| Infinitive | `-moq` | `bor-moq` |
| Present / future | `-a` after a consonant, `-y` after a vowel, then person | `bor-a-di`, `oʻqi-y-man`, `bor-a-siz-lar` |
| Progressive | `-yap`, `-yotib`, `-moqda` | `oʻqi-yap-ti` |
| Past | `-di`, then person `-m`, `-ng`, `-k`, `-ngiz`, `-lar` | `bor-di-k`, `oʻt-di-ngiz-lar` |
| Past participle / perfect | `-gan` | `oʻrgat-gan-siz` |
| Present participle | `-yotgan`, `-adigan` / `-ydigan` | `ish+la-yotgan` |
| Negation | `-ma`, `-mas` | `boʻl-ma-y-di`, `boʻl-mas` |
| Converbs | `-ib` / `-b`, `-gach`, `-guncha`, `-sa` (condition) | `izgʻi-b`, `kel-gach` |
| Imperative / wish | `-sin`, `-ing`, `-ylik` | `bor-sin` |

### Derivation (always `+`)

| What | Example |
|:--|:--|
| Verb from noun: `-la`, `-lash`, `-a` | `ish+la`, `gap+lash`, `bosh+la-di` |
| Voice: passive `-il`/`-l`/`-in`, causative `-tir`/`-dir`/`-ir`/`-t`/`-iz`, reflexive `-in`, reciprocal `-ish`/`-sh` | `oʻch+ir+il-di`, `bil+dir+ish`, `tarqa+l+ish-i-dan` |
| Verbal noun `-ish`/`-sh`, `-uv`/`-v` | `bos+ish-ingiz`, `portla+sh` |
| Noun/adjective: `-lik`/`-lig`, `-chi`, `-li`, `-siz`, `-gi`/`-ki`, `-iy`, `-ta`, `-inchi`, `-cha` (small), `-roq` (more) | `oʻn+ta+lik-ni`, `bir+inchi`, `qonun+iy` |
| Prefixes: `be-`, `no-`, `ba-`, `ser-`, `kam-` | `ser+hasham`, `no+toʻgʻri` |

Sound changes stay with the suffix: *-lik* becomes *-lig* before a vowel, so `chiq-mas+lig-i-ni`.

### When to keep things whole

- **Loanwords and names:** don't split inside the foreign stem: `shveytsariya+lik-lar`, `kapuchino`.
- **Stem changed by the suffix:** keep it whole. *oʻrgat* (teach) comes from *oʻrgan* (learn), but the *n* is gone, so `oʻrgat-gan-siz` is ok.
- **Fossilized words** that no speaker would split today: keep whole and add `?` if unsure (`qoʻngʻiroq?`).
- **Same-looking suffixes:** decide by meaning. *ish+chi* (worker, derivation) vs *sen-chi* ("and you?", clitic); *bil+dir* (make known, causative) vs *talaba-dir* ("is a student", clitic).

## 6. Worked examples from the sheet

| Word | Proposed | Your answer | Why |
|:--|:--|:--|:--|
| ruchkalarini | ruchka-lar-i-ni | `ok` | plural, possessive, accusative, all inflection |
| boʻyadim | boʻya-di-m | `ok` | past + 1st person |
| koʻchasizlar | koʻch-a-siz-lar | `ok` | present + 2nd person + plural |
| oʻrgatgansiz | oʻrgat-gan-siz | `ok` | stem changed (oʻrgan → oʻrgat), keep whole |
| boshladi | boshla-di | `bosh+la-di` | -la makes a verb from *bosh* |
| oʻchirasizlar | oʻchir-a-siz-lar | `oʻch+ir-a-siz-lar` | -ir is causative |
| boʻlmaydi | boʻl-ma-ydi | `boʻl-ma-y-di` | present -y and 3rd person -di are two pieces |
| kirishni | kir-ish-ni | `kir+ish-ni` | verbal noun is derivation |
| bildirish | bil-dir-ish | `bil+dir+ish` | causative and verbal noun |
| tarqalishidan | tarqa-li-sh-i-dan | `tarqa+l+ish-i-dan` | passive -l, verbal noun -ish |
| oʻchirildi | oʻchir-ildi | `oʻch+ir+il-di` | affix was not split |
| qonuniylashtirilishi | qonuniylash-tirilishi | `qonun+iy+lash+tir+il+ish-i` | affix was not split |
| gaplashiladigan | gaplash-iladigan | `gap+lash+il-adigan` | -adigan is one piece |
| ishlayotgan | ishla-yotgan | `ish+la-yotgan` | missing border inside the stem |
| oʻrtalarigacha | oʻrtalar-i-ga-cha | `oʻrta-lar-i-gacha` | plural missed; -gacha is one piece |
| chiqmasligini | chiq-mas-li-gi-ni | `chiq-mas+lig-i-ni` | -lik/-lig is one piece |
| izgʻib | izgʻ-ib | `izgʻi-b` | stem is *izgʻi*, converb -b |
| birinchi | bir-inchi | `bir+inchi` | ordinal is derivation |
| serhasham | serhasha-m | `ser+hasham` | prefix ser-, no suffix |
| qoʻngʻiroq | qoʻngʻi-roq | `qoʻngʻiroq` | one root |
| shveytsariyaliklar | shveytsariyalik-lar | `shveytsariya+lik-lar` | loanword stem kept whole |

## 7. Order of work

1. **Rows 1–100, UniMorph (about 15 min).** Most should be `ok` or need only a `+` inside the stem. If you see the same mistake more than twice, write a note in the first empty column next to the row: that means the segmenter has a bug.
2. **Rows 101–200, FLORES (about 45 min, in two batches of 50).** Expect to rewrite many of them, especially the 12 marked "affix not split".
3. Read your answers once more, looking only for consistency: is the same suffix always split the same way?

## 8. Saving

Excel: **File → Save As → "CSV UTF-8 (Comma delimited)"**, same file name. Plain "CSV" can break ʻ, ʼ and other special letters. Then tell me it's done.

## 9. What happens next

1. I check every answer automatically (letters must match the word) and send back any row with a typo.
2. Segmenter accuracy: share of `ok` rows, and which suffixes it gets wrong, separately for UniMorph and FLORES.
3. Alignment on your 100 FLORES words as gold, twice: inflectional borders only (`-`), and all borders (`-` and `+`), old vs new spelling. With 100 words the intervals will be wide; it is a sanity check.
4. Section 3.13 and a Log line in both docs, and a short summary for Thursday's call.
