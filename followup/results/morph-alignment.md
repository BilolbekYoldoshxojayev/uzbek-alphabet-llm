# Do token cuts fall on the stem border? Old vs new spelling

Gold: the stem given by UzMorphAnalyser 0.0.22 (rule-based, Salaev). Only the border between stem and suffixes is checked,
not the borders between suffixes. Words: unique lowercase words of FLORES dev that the analyser splits into stem + suffix.
Suffixed words: 1813; of these 1813 contain a letter that changes in the new alphabet. Skipped: {'no_suffix': 306, 'stem_not_prefix': 0, 'irregular_conversion': 26, 'error': 0}.

- **border hit** = there is a cut exactly between stem and suffixes.
- **stem whole + hit** = border hit and no cut inside the stem.
- **one piece** = the whole word is a single token, so no border can be hit.

## Words that change in the new alphabet (1813)

| tokenizer | border hit, old | new | stem whole + hit, old | new | one piece, old | new | cuts per word, old | new |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| Scratch 400M | 26.2% | 26.1% | 21.3% | 21.2% | 37.7% | 37.3% | 0.78 | 0.78 |
| Scratch 4.4B | 25.1% | 25.3% | 20.5% | 20.6% | 39.4% | 39.4% | 0.75 | 0.75 |
| Gemma 3 | 46.5% | 45.2% | 10.9% | 11.7% | 0.2% | 0.1% | 2.91 | 2.74 |
| Qwen 2.5 | 50.8% | 45.7% | 5.8% | 7.8% | 0.1% | 0.0% | 3.49 | 3.15 |
| Llama 3.x | 50.5% | 44.0% | 6.7% | 9.4% | 0.1% | 0.1% | 3.42 | 3.03 |
| GPT-4o (o200k) | 47.9% | 46.5% | 13.5% | 12.9% | 0.3% | 0.0% | 2.51 | 2.60 |

## All suffixed words (1813)

| tokenizer | border hit, old | new | stem whole + hit, old | new | one piece, old | new | cuts per word, old | new |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| Scratch 400M | 26.2% | 26.1% | 21.3% | 21.2% | 37.7% | 37.3% | 0.78 | 0.78 |
| Scratch 4.4B | 25.1% | 25.3% | 20.5% | 20.6% | 39.4% | 39.4% | 0.75 | 0.75 |
| Gemma 3 | 46.5% | 45.2% | 10.9% | 11.7% | 0.2% | 0.1% | 2.91 | 2.74 |
| Qwen 2.5 | 50.8% | 45.7% | 5.8% | 7.8% | 0.1% | 0.0% | 3.49 | 3.15 |
| Llama 3.x | 50.5% | 44.0% | 6.7% | 9.4% | 0.1% | 0.1% | 3.42 | 3.03 |
| GPT-4o (o200k) | 47.9% | 46.5% | 13.5% | 12.9% | 0.3% | 0.0% | 2.51 | 2.60 |

## Sample of gold stems, to check by hand

| word | stem + suffixes |
|:--|:--|
| boʻlgan | boʻl + gan |
| oʻtkazayotgan | oʻtkaz + ayotgan |
| oʻtib | oʻt + ib |
| foydalanishda | foydalan + ishda |
| chiqargan | chiq + argan |
| ishonishini | ishon + ishini |
| tushdi | tush + di |
| solishni | sol + ishni |
| topshirgan | topshir + gan |
| yaxshiroq | yaxshi + roq |
| dushanbada | dushanba + da |
| chiqarildi | chiq + arildi |
| oshiradigan | oshir + adigan |
| yumushlarini | yumush + larini |
| boʻlmaganligi | boʻl + maganligi |
| oʻqituvchisi | oʻqituvchi + si |
| koʻrishimiz | koʻr + ishimiz |
| bosishingiz | bos + ishingiz |
| urushida | urush + ida |
| yaqinlashtirishni | yaqinla + shtirishni |
| boʻlishlarini | boʻlish + larini |
| boricha | bori + cha |
| oʻqimaydi | oʻqi + maydi |
| koʻchganini | koʻchgan + ini |
| koʻrishlari | koʻrish + lari |
| qurilish | qur + ilish |
| uchiradi | uchir + adi |
| gʻoyaga | gʻoya + ga |
| kirishga | kir + ishga |
| inshootlardan | inshoot + lardan |
| koʻchirilgan | koʻchir + ilgan |
| boʻlishini | boʻl + ishini |
| choyshab | choysha + b |
| ixtisoslashgan | ixtisosla + shgan |
| topshirish | topshir + ish |
| goʻzal | goʻza + l |
| oʻzingizga | oʻz + ingizga |
| tushayotgan | tush + ayotgan |
| oʻqimoqchi | oʻqi + moqchi |
| tortishuvlar | tortishuv + lar |
| koʻpriklari | koʻprik + lari |
