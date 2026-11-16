# How the same words are cut as the tokenizer sees more data

BPE, 16,000 pieces, byte-level, same settings as the from-scratch experiment. One tokenizer per spelling per size.
Sizes are every 1000th, 100th, 10th and every line of the training corpus (393 MB).
Pieces are separated by `·`. Morpheme splits are mine and not verified.

## Summary over the 20 words

| data | old pieces | new pieces | words cut in the same places | old cuts on a morpheme border | new cuts on a morpheme border | training time, both |
|:--|--:|--:|--:|--:|--:|--:|
| 0.1% (2,122 lines) | 43 | 43 | 20 of 20 | 18/23 | 18/23 | 8 s |
| 1% (21,213 lines) | 41 | 41 | 20 of 20 | 16/21 | 16/21 | 12 s |
| 10% (212,127 lines) | 40 | 40 | 20 of 20 | 15/20 | 15/20 | 26 s |
| 100% (2,121,262 lines) | 40 | 40 | 19 of 20 | 16/20 | 15/20 | 102 s |

## oʻqituvchilarimizdan → öqituvçilarimizdan  (morphemes: öqi-t-uvçi-lar-imiz-dan)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | oʻqituvchi·larimizdan | 2 | öqituvçi·larimizdan | 2 |
| 1% (21,213 lines) | oʻqituvchi·larimizdan | 2 | öqituvçi·larimizdan | 2 |
| 10% (212,127 lines) | oʻqituvchi·larimizdan | 2 | öqituvçi·larimizdan | 2 |
| 100% (2,121,262 lines) | oʻqituvchi·larimizdan | 2 | öqituvçi·larimizdan | 2 |

## ishlatilmoqda → işlatilmoqda  (morphemes: işla-t-il-moqda)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | ishlati·lmoqda | 2 | işlati·lmoqda | 2 |
| 1% (21,213 lines) | ishlati·lmoqda | 2 | işlati·lmoqda | 2 |
| 10% (212,127 lines) | ishlati·lmoqda | 2 | işlati·lmoqda | 2 |
| 100% (2,121,262 lines) | ishla·tilmoqda | 2 | işlati·lmoqda | 2 |

## chiqarilgan → çiqarilgan  (morphemes: çiq-ar-il-gan)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | chiqarilgan | 1 | çiqarilgan | 1 |
| 1% (21,213 lines) | chiqarilgan | 1 | çiqarilgan | 1 |
| 10% (212,127 lines) | chiqarilgan | 1 | çiqarilgan | 1 |
| 100% (2,121,262 lines) | chiqarilgan | 1 | çiqarilgan | 1 |

## oʻzgartirishlar → özgartirişlar  (morphemes: özgar-tir-iş-lar)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | oʻzgartirish·lar | 2 | özgartiriş·lar | 2 |
| 1% (21,213 lines) | oʻzgartirishlar | 1 | özgartirişlar | 1 |
| 10% (212,127 lines) | oʻzgartirishlar | 1 | özgartirişlar | 1 |
| 100% (2,121,262 lines) | oʻzgartirishlar | 1 | özgartirişlar | 1 |

## tushuntirish → tuşuntiriş  (morphemes: tuşun-tir-iş)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | tushun·tirish | 2 | tuşun·tiriş | 2 |
| 1% (21,213 lines) | tushuntirish | 1 | tuşuntiriş | 1 |
| 10% (212,127 lines) | tushuntirish | 1 | tuşuntiriş | 1 |
| 100% (2,121,262 lines) | tushuntirish | 1 | tuşuntiriş | 1 |

## gʻalabasini → ğalabasini  (morphemes: ğalaba-si-ni)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | gʻa·lab·asini | 3 | ğa·lab·asini | 3 |
| 1% (21,213 lines) | gʻalab·asini | 2 | ğalab·asini | 2 |
| 10% (212,127 lines) | gʻalab·asini | 2 | ğalab·asini | 2 |
| 100% (2,121,262 lines) | gʻalab·asini | 2 | ğalab·asini | 2 |

## koʻrsatilgan → körsatilgan  (morphemes: kör-sat-il-gan)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | koʻrsatilgan | 1 | körsatilgan | 1 |
| 1% (21,213 lines) | koʻrsatilgan | 1 | körsatilgan | 1 |
| 10% (212,127 lines) | koʻrsatilgan | 1 | körsatilgan | 1 |
| 100% (2,121,262 lines) | koʻrsatilgan | 1 | körsatilgan | 1 |

## boshqarmasining → boşqarmasining  (morphemes: boşqar-ma-si-ning)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | boshqar·masining | 2 | boşqar·masining | 2 |
| 1% (21,213 lines) | boshqar·masining | 2 | boşqar·masining | 2 |
| 10% (212,127 lines) | boshqar·masining | 2 | boşqar·masining | 2 |
| 100% (2,121,262 lines) | boshqar·masining | 2 | boşqar·masining | 2 |

## oʻrganishmoqda → örganişmoqda  (morphemes: örgan-iş-moqda)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | oʻrganish·moqda | 2 | örganiş·moqda | 2 |
| 1% (21,213 lines) | oʻrganish·moqda | 2 | örganiş·moqda | 2 |
| 10% (212,127 lines) | oʻrganish·moqda | 2 | örganiş·moqda | 2 |
| 100% (2,121,262 lines) | oʻrganish·moqda | 2 | örganiş·moqda | 2 |

## toʻgʻrilash → töğrilaş  (morphemes: töğri-la-ş)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | toʻgʻri·lash | 2 | töğri·laş | 2 |
| 1% (21,213 lines) | toʻgʻri·lash | 2 | töğri·laş | 2 |
| 10% (212,127 lines) | toʻgʻri·lash | 2 | töğri·laş | 2 |
| 100% (2,121,262 lines) | toʻgʻri·lash | 2 | töğri·laş | 2 |

## shaharlarimizda → şaharlarimizda  (morphemes: şahar-lar-imiz-da)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | shahar·larimizda | 2 | şahar·larimizda | 2 |
| 1% (21,213 lines) | shahar·larimiz·da | 3 | şahar·larimiz·da | 3 |
| 10% (212,127 lines) | shahar·larimizda | 2 | şahar·larimizda | 2 |
| 100% (2,121,262 lines) | shahar·larimizda | 2 | şahar·larimizda | 2 |

## kechikishlar → keçikişlar  (morphemes: keç-ik-iş-lar)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | kechik·ish·lar | 3 | keçik·iş·lar | 3 |
| 1% (21,213 lines) | kechi·kish·lar | 3 | keçi·kiş·lar | 3 |
| 10% (212,127 lines) | kechi·kish·lar | 3 | keçi·kiş·lar | 3 |
| 100% (2,121,262 lines) | kechi·kish·lar | 3 | keçi·kiş·lar | 3 |

## yoʻlovchilarning → yölovçilarning  (morphemes: yöl-ovçi-lar-ning)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | yoʻlovchi·larning | 2 | yölovçi·larning | 2 |
| 1% (21,213 lines) | yoʻlovchi·larning | 2 | yölovçi·larning | 2 |
| 10% (212,127 lines) | yoʻlovchi·larning | 2 | yölovçi·larning | 2 |
| 100% (2,121,262 lines) | yoʻlovchi·larning | 2 | yölovçi·larning | 2 |

## togʻlarida → toğlarida  (morphemes: toğ-lar-i-da)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | togʻ·larida | 2 | toğ·larida | 2 |
| 1% (21,213 lines) | togʻ·larida | 2 | toğ·larida | 2 |
| 10% (212,127 lines) | togʻ·larida | 2 | toğ·larida | 2 |
| 100% (2,121,262 lines) | togʻ·larida | 2 | toğ·larida | 2 |

## qoʻshiqchilar → qöşiqçilar  (morphemes: qöşiq-çi-lar)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | qoʻshiq·chilar | 2 | qöşiq·çilar | 2 |
| 1% (21,213 lines) | qoʻshiq·chilar | 2 | qöşiq·çilar | 2 |
| 10% (212,127 lines) | qoʻshiq·chilar | 2 | qöşiq·çilar | 2 |
| 100% (2,121,262 lines) | qoʻshiq·chilar | 2 | qöşiq·çilar | 2 |

## ishonchsizlik → işonçsizlik  (morphemes: işon-ç-siz-lik)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | ishonch·sizlik | 2 | işonç·sizlik | 2 |
| 1% (21,213 lines) | ishonch·sizlik | 2 | işonç·sizlik | 2 |
| 10% (212,127 lines) | ishonch·sizlik | 2 | işonç·sizlik | 2 |
| 100% (2,121,262 lines) | ishonch·sizlik | 2 | işonç·sizlik | 2 |

## choʻmilayotgan → çömilayotgan  (morphemes: çöm-il-ayotgan)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | choʻ·mi·layotgan | 3 | çö·mi·layotgan | 3 |
| 1% (21,213 lines) | choʻ·mi·layotgan | 3 | çö·mi·layotgan | 3 |
| 10% (212,127 lines) | choʻ·mi·layotgan | 3 | çö·mi·layotgan | 3 |
| 100% (2,121,262 lines) | choʻ·mi·layotgan | 3 | çö·mi·layotgan | 3 |

## bogʻchasidagi → boğçasidagi  (morphemes: boğ-ça-si-da-gi)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | bogʻ·cha·sidagi | 3 | boğ·ça·sidagi | 3 |
| 1% (21,213 lines) | bogʻ·cha·sidagi | 3 | boğ·ça·sidagi | 3 |
| 10% (212,127 lines) | bogʻ·cha·sidagi | 3 | boğ·ça·sidagi | 3 |
| 100% (2,121,262 lines) | bogʻ·cha·sidagi | 3 | boğ·ça·sidagi | 3 |

## oʻylamasdan → öylamasdan  (morphemes: öyla-mas-dan)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | oʻyla·masdan | 2 | öyla·masdan | 2 |
| 1% (21,213 lines) | oʻyla·masdan | 2 | öyla·masdan | 2 |
| 10% (212,127 lines) | oʻyla·masdan | 2 | öyla·masdan | 2 |
| 100% (2,121,262 lines) | oʻyla·masdan | 2 | öyla·masdan | 2 |

## soʻzlashuvchilar → sözlaşuvçilar  (morphemes: söz-la-ş-uvçi-lar)

| data | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| 0.1% (2,122 lines) | soʻz·lash·uvchilar | 3 | söz·laş·uvçilar | 3 |
| 1% (21,213 lines) | soʻz·lash·uvchilar | 3 | söz·laş·uvçilar | 3 |
| 10% (212,127 lines) | soʻz·lash·uvchilar | 3 | söz·laş·uvçilar | 3 |
| 100% (2,121,262 lines) | soʻz·lash·uvchilar | 3 | söz·laş·uvçilar | 3 |

