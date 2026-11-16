# Old vs new spelling: tokenizers trained on 400M and on 4.4B characters

BPE, 16,000 pieces, byte-level, one tokenizer per spelling. 400M = the tokenizers from the from-scratch experiment.
4.4B = all of FineWeb-2 Uzbek Latin after the Uzbek-only filter: 1,210,404 documents, 20,289,799 lines, 4,379,963,622 characters in old spelling, 4,208,482,409 in new.
Training time on 4.4B: old 541.8 s, new 767.0 s.

## Summary

| data | old pieces (60 words) | new pieces | words cut in the same places | old cuts on a morpheme border (part A) | new cuts on a morpheme border (part A) |
|:--|--:|--:|--:|--:|--:|
| 400M | 83 | 83 | 60 of 60 | 15 of 20 | 15 of 20 |
| 4.4B | 82 | 81 | 59 of 60 | 15 of 20 | 14 of 19 |

## A. Hand-picked suffix-rich words (morpheme splits are mine, not verified)

| word | data | old pieces | n | new pieces | n |
|:--|:--|:--|--:|:--|--:|
| oʻqituvchilarimizdan (öqi-t-uvçi-lar-imiz-dan) | 400M | oʻqituvchi·larimizdan | 2 | öqituvçi·larimizdan | 2 |
|  | 4.4B | oʻqituvchi·larimizdan | 2 | öqituvçi·larimizdan | 2 |
| ishlatilmoqda (işla-t-il-moqda) | 400M | ishlati·lmoqda | 2 | işlati·lmoqda | 2 |
|  | 4.4B | ishlati·lmoqda | 2 | işlati·lmoqda | 2 |
| chiqarilgan (çiq-ar-il-gan) | 400M | chiqarilgan | 1 | çiqarilgan | 1 |
|  | 4.4B | chiqarilgan | 1 | çiqarilgan | 1 |
| oʻzgartirishlar (özgar-tir-iş-lar) | 400M | oʻzgartirishlar | 1 | özgartirişlar | 1 |
|  | 4.4B | oʻzgartirishlar | 1 | özgartirişlar | 1 |
| tushuntirish (tuşun-tir-iş) | 400M | tushuntirish | 1 | tuşuntiriş | 1 |
|  | 4.4B | tushuntirish | 1 | tuşuntiriş | 1 |
| gʻalabasini (ğalaba-si-ni) | 400M | gʻalab·asini | 2 | ğalab·asini | 2 |
|  | 4.4B | gʻalab·asini | 2 | ğalab·asini | 2 |
| koʻrsatilgan (kör-sat-il-gan) | 400M | koʻrsatilgan | 1 | körsatilgan | 1 |
|  | 4.4B | koʻrsatilgan | 1 | körsatilgan | 1 |
| boshqarmasining (boşqar-ma-si-ning) | 400M | boshqar·masining | 2 | boşqar·masining | 2 |
|  | 4.4B | boshqar·masining | 2 | boşqar·masining | 2 |
| oʻrganishmoqda (örgan-iş-moqda) | 400M | oʻrganish·moqda | 2 | örganiş·moqda | 2 |
|  | 4.4B | oʻrganish·moqda | 2 | örganiş·moqda | 2 |
| toʻgʻrilash (töğri-la-ş) | 400M | toʻgʻri·lash | 2 | töğri·laş | 2 |
|  | 4.4B | toʻgʻri·lash | 2 | töğri·laş | 2 |
| shaharlarimizda (şahar-lar-imiz-da) | 400M | shahar·larimizda | 2 | şahar·larimizda | 2 |
|  | 4.4B | shahar·larimizda | 2 | şahar·larimizda | 2 |
| kechikishlar (keç-ik-iş-lar) | 400M | kechi·kish·lar | 3 | keçi·kiş·lar | 3 |
|  | 4.4B | kechi·kish·lar | 3 | keçi·kiş·lar | 3 |
| yoʻlovchilarning (yöl-ovçi-lar-ning) | 400M | yoʻlovchi·larning | 2 | yölovçi·larning | 2 |
|  | 4.4B | yoʻlovchi·larning | 2 | yölovçi·larning | 2 |
| togʻlarida (toğ-lar-i-da) | 400M | togʻ·larida | 2 | toğ·larida | 2 |
|  | 4.4B | togʻ·larida | 2 | toğ·larida | 2 |
| qoʻshiqchilar (qöşiq-çi-lar) | 400M | qoʻshiq·chilar | 2 | qöşiq·çilar | 2 |
|  | 4.4B | qoʻshiq·chilar | 2 | qöşiq·çilar | 2 |
| ishonchsizlik (işon-ç-siz-lik) | 400M | ishonch·sizlik | 2 | işonç·sizlik | 2 |
|  | 4.4B | ishonch·sizlik | 2 | işonç·sizlik | 2 |
| choʻmilayotgan (çöm-il-ayotgan) | 400M | choʻ·mi·layotgan | 3 | çö·mi·layotgan | 3 |
|  | 4.4B | choʻ·mi·layotgan | 3 | çö·mi·layotgan | 3 |
| bogʻchasidagi (boğ-ça-si-da-gi) | 400M | bogʻ·cha·sidagi | 3 | boğ·ça·sidagi | 3 |
|  | 4.4B | bogʻ·cha·sidagi | 3 | boğça·sidagi | 2 |
| oʻylamasdan (öyla-mas-dan) | 400M | oʻyla·masdan | 2 | öyla·masdan | 2 |
|  | 4.4B | oʻyla·masdan | 2 | öyla·masdan | 2 |
| soʻzlashuvchilar (söz-la-ş-uvçi-lar) | 400M | soʻz·lash·uvchilar | 3 | söz·laş·uvçilar | 3 |
|  | 4.4B | soʻz·lash·uvchilar | 3 | söz·laş·uvçilar | 3 |

## B. Most frequent long changed words in FLORES dev

| word | data | old pieces | n | new pieces | n |
|:--|:--|:--|--:|:--|--:|
| joylashgan | 400M | joylashgan | 1 | joylaşgan | 1 |
|  | 4.4B | joylashgan | 1 | joylaşgan | 1 |
| koʻpincha | 400M | koʻpincha | 1 | köpinça | 1 |
|  | 4.4B | koʻpincha | 1 | köpinça | 1 |
| qoʻshimcha | 400M | qoʻshimcha | 1 | qöşimça | 1 |
|  | 4.4B | qoʻshimcha | 1 | qöşimça | 1 |
| shuningdek | 400M | shuningdek | 1 | şuningdek | 1 |
|  | 4.4B | shuningdek | 1 | şuningdek | 1 |
| oʻrganish | 400M | oʻrganish | 1 | örganiş | 1 |
|  | 4.4B | oʻrganish | 1 | örganiş | 1 |
| boʻlsangiz | 400M | boʻlsangiz | 1 | bölsangiz | 1 |
|  | 4.4B | boʻlsangiz | 1 | bölsangiz | 1 |
| foydalanish | 400M | foydalanish | 1 | foydalaniş | 1 |
|  | 4.4B | foydalanish | 1 | foydalaniş | 1 |
| shunchaki | 400M | shunchaki | 1 | şunçaki | 1 |
|  | 4.4B | shunchaki | 1 | şunçaki | 1 |
| yorugʻlik | 400M | yorugʻlik | 1 | yoruğlik | 1 |
|  | 4.4B | yorugʻlik | 1 | yoruğlik | 1 |
| oʻrtasidagi | 400M | oʻrtasidagi | 1 | örtasidagi | 1 |
|  | 4.4B | oʻrtasidagi | 1 | örtasidagi | 1 |
| koʻrsatadi | 400M | koʻrsatadi | 1 | körsatadi | 1 |
|  | 4.4B | koʻrsatadi | 1 | körsatadi | 1 |
| boʻlmagan | 400M | boʻlmagan | 1 | bölmagan | 1 |
|  | 4.4B | boʻlmagan | 1 | bölmagan | 1 |
| oʻzlarining | 400M | oʻzlarining | 1 | özlarining | 1 |
|  | 4.4B | oʻzlarining | 1 | özlarining | 1 |
| toʻgʻrisida | 400M | toʻgʻrisida | 1 | töğrisida | 1 |
|  | 4.4B | toʻgʻrisida | 1 | töğrisida | 1 |
| toʻgʻrisidagi | 400M | toʻgʻrisidagi | 1 | töğrisidagi | 1 |
|  | 4.4B | toʻgʻrisidagi | 1 | töğrisidagi | 1 |
| yaxshiroq | 400M | yaxshiroq | 1 | yaxşiroq | 1 |
|  | 4.4B | yaxshiroq | 1 | yaxşiroq | 1 |
| boʻladigan | 400M | boʻladigan | 1 | böladigan | 1 |
|  | 4.4B | boʻladigan | 1 | böladigan | 1 |
| cheklangan | 400M | cheklangan | 1 | çeklangan | 1 |
|  | 4.4B | cheklangan | 1 | çeklangan | 1 |
| boshqacha | 400M | boshqacha | 1 | boşqaça | 1 |
|  | 4.4B | boshqacha | 1 | boşqaça | 1 |
| tushunish | 400M | tushunish | 1 | tuşuniş | 1 |
|  | 4.4B | tushunish | 1 | tuşuniş | 1 |
| aytishicha | 400M | aytishicha | 1 | aytişiça | 1 |
|  | 4.4B | aytishicha | 1 | aytişiça | 1 |
| chiqarilgan | 400M | chiqarilgan | 1 | çiqarilgan | 1 |
|  | 4.4B | chiqarilgan | 1 | çiqarilgan | 1 |
| yetarlicha | 400M | yetarlicha | 1 | yetarliça | 1 |
|  | 4.4B | yetarlicha | 1 | yetarliça | 1 |
| oʻzgarishlar | 400M | oʻzgarishlar | 1 | özgarişlar | 1 |
|  | 4.4B | oʻzgarishlar | 1 | özgarişlar | 1 |
| tashkilot | 400M | tashkilot | 1 | taşkilot | 1 |
|  | 4.4B | tashkilot | 1 | taşkilot | 1 |
| ataluvchi | 400M | at·al·uvchi | 3 | at·al·uvçi | 3 |
|  | 4.4B | atal·uvchi | 2 | atal·uvçi | 2 |
| koʻpchilik | 400M | koʻpchilik | 1 | köpçilik | 1 |
|  | 4.4B | koʻpchilik | 1 | köpçilik | 1 |
| boʻlishiga | 400M | boʻlishiga | 1 | bölişiga | 1 |
|  | 4.4B | boʻlishiga | 1 | bölişiga | 1 |
| tashqarida | 400M | tashqarida | 1 | taşqarida | 1 |
|  | 4.4B | tashqarida | 1 | taşqarida | 1 |
| qoʻngʻiroq | 400M | qoʻngʻiroq | 1 | qönğiroq | 1 |
|  | 4.4B | qoʻngʻiroq | 1 | qönğiroq | 1 |
| chiqarish | 400M | chiqarish | 1 | çiqariş | 1 |
|  | 4.4B | chiqarish | 1 | çiqariş | 1 |
| boshlandi | 400M | boshlandi | 1 | boşlandi | 1 |
|  | 4.4B | boshlandi | 1 | boşlandi | 1 |
| oʻtkazilgan | 400M | oʻtkazilgan | 1 | ötkazilgan | 1 |
|  | 4.4B | oʻtkazilgan | 1 | ötkazilgan | 1 |
| qoʻshilgan | 400M | qoʻshilgan | 1 | qöşilgan | 1 |
|  | 4.4B | qoʻshilgan | 1 | qöşilgan | 1 |
| shahridagi | 400M | shahridagi | 1 | şahridagi | 1 |
|  | 4.4B | shahridagi | 1 | şahridagi | 1 |
| soʻzlariga | 400M | soʻzlariga | 1 | sözlariga | 1 |
|  | 4.4B | soʻzlariga | 1 | sözlariga | 1 |
| koʻpchiligi | 400M | koʻpchiligi | 1 | köpçiligi | 1 |
|  | 4.4B | koʻpchiligi | 1 | köpçiligi | 1 |
| anglatuvchi | 400M | anglat·uvchi | 2 | anglat·uvçi | 2 |
|  | 4.4B | anglat·uvchi | 2 | anglat·uvçi | 2 |
| oʻxshaydi | 400M | oʻxshaydi | 1 | öxşaydi | 1 |
|  | 4.4B | oʻxshaydi | 1 | öxşaydi | 1 |
| oʻzlarini | 400M | oʻzlarini | 1 | özlarini | 1 |
|  | 4.4B | oʻzlarini | 1 | özlarini | 1 |

