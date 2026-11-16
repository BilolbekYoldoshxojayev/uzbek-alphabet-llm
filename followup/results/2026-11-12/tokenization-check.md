# Old vs new spelling: token pieces of the same word

Pieces are separated by `·`. `<byte>` or `<c3..>` means the tokenizer cut a letter into raw UTF-8 bytes.
Each word was tokenized with a leading space, as it appears inside a sentence.
Scratch, separate = the old-spelling tokenizer on the old word and the new-spelling tokenizer on the new word.

## A. Hand-picked suffix-rich words

### oʻqituvchilarimizdan → öqituvçilarimizdan  (my morpheme split, please verify: öqi-t-uvçi-lar-imiz-dan)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | oʻqituvchi·larimizdan | 2 | öqituvçi·larimizdan | 2 |
| Scratch, shared | oʻqituvchi·larimizdan | 2 | öqituvçi·larimizdan | 2 |
| Gemma 3 | o·ʻ·q·it·uv·ch·ilar·imiz·dan | 9 | ö·q·it·uv·ç·ilar·imiz·dan | 8 |
| Qwen 2.5 | o·ʻ·q·it·uv·ch·ilar·im·iz·dan | 10 | ö·q·it·uv·ç·ilar·im·iz·dan | 9 |
| Llama 3.x | o·<byte>·<byte>·q·it·uv·ch·ilar·imiz·dan | 10 | ö·q·it·uv·ç·ilar·imiz·dan | 8 |
| GPT-4o (o200k) | oʻ·q·it·uv·chilar·imiz·dan | 7 | ö·q·it·uv·ç·ilar·imiz·dan | 8 |

### ishlatilmoqda → işlatilmoqda  (my morpheme split, please verify: işla-t-il-moqda)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | ishlati·lmoqda | 2 | işlati·lmoqda | 2 |
| Scratch, shared | ishlati·lmoqda | 2 | işlati·lmoqda | 2 |
| Gemma 3 | ish·lat·il·mo·qda | 5 | iş·lat·il·mo·qda | 5 |
| Qwen 2.5 | is·h·lat·il·mo·q·da | 7 | iş·lat·il·mo·q·da | 6 |
| Llama 3.x | is·h·lat·il·mo·q·da | 7 | iş·lat·il·mo·q·da | 6 |
| GPT-4o (o200k) | ishl·atil·moqda | 3 | iş·lat·il·moqda | 4 |

### chiqarilgan → çiqarilgan  (my morpheme split, please verify: çiq-ar-il-gan)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | chiqarilgan | 1 | çiqarilgan | 1 |
| Scratch, shared | chiqarilgan | 1 | çiqarilgan | 1 |
| Gemma 3 | chiqar·ilgan | 2 | ç·iq·ar·ilgan | 4 |
| Qwen 2.5 | ch·iq·ar·il·gan | 5 | ç·iq·ar·il·gan | 5 |
| Llama 3.x | ch·iq·ar·il·gan | 5 | ç·iq·ar·il·gan | 5 |
| GPT-4o (o200k) | chiqar·ilgan | 2 | ç·i·qar·ilgan | 4 |

### oʻzgartirishlar → özgartirişlar  (my morpheme split, please verify: özgar-tir-iş-lar)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | oʻzgartirishlar | 1 | özgartirişlar | 1 |
| Scratch, shared | oʻzgartirish·lar | 2 | özgartiriş·lar | 2 |
| Gemma 3 | o·ʻ·z·gart·irish·lar | 6 | öz·gart·iri·ş·lar | 5 |
| Qwen 2.5 | o·ʻ·z·gart·ir·ish·lar | 7 | öz·gart·iriş·lar | 4 |
| Llama 3.x | o·<byte>·<byte>·z·gart·ir·ish·lar | 8 | öz·gart·iri·ş·lar | 5 |
| GPT-4o (o200k) | oʻ·zg·art·irish·lar | 5 | öz·gart·iriş·lar | 4 |

### tushuntirish → tuşuntiriş  (my morpheme split, please verify: tuşun-tir-iş)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | tushuntirish | 1 | tuşuntiriş | 1 |
| Scratch, shared | tushuntirish | 1 | tuşuntiriş | 1 |
| Gemma 3 | t·ush·unt·irish | 4 | tu·ş·unt·iri·ş | 5 |
| Qwen 2.5 | t·ush·unt·ir·ish | 5 | tu·ş·unt·iriş | 4 |
| Llama 3.x | t·ush·unt·ir·ish | 5 | tu·ş·unt·iri·ş | 5 |
| GPT-4o (o200k) | tush·unt·irish | 3 | tu·ş·unt·iriş | 4 |

### gʻalabasini → ğalabasini  (my morpheme split, please verify: ğalaba-si-ni)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | gʻalab·asini | 2 | ğalab·asini | 2 |
| Scratch, shared | gʻalab·asini | 2 | ğalab·asini | 2 |
| Gemma 3 | g·ʻ·al·abas·ini | 5 | ğ·al·abas·ini | 4 |
| Qwen 2.5 | g·ʻ·al·ab·as·ini | 6 | <byte>·<byte>·al·ab·as·ini | 6 |
| Llama 3.x | g·<byte>·<byte>·al·ab·as·ini | 7 | ğ·al·ab·as·ini | 5 |
| GPT-4o (o200k) | g·ʻ·al·abas·ini | 5 | ğ·al·abas·ini | 4 |

### koʻrsatilgan → körsatilgan  (my morpheme split, please verify: kör-sat-il-gan)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | koʻrsatilgan | 1 | körsatilgan | 1 |
| Scratch, shared | koʻrsatilgan | 1 | körsatilgan | 1 |
| Gemma 3 | ko·ʻ·rs·at·ilgan | 5 | kör·sat·ilgan | 3 |
| Qwen 2.5 | ko·ʻ·rs·at·il·gan | 6 | kö·rs·at·il·gan | 5 |
| Llama 3.x | ko·<byte>·<byte>·rs·at·il·gan | 7 | kö·rs·at·il·gan | 5 |
| GPT-4o (o200k) | koʻ·rs·atil·gan | 4 | kör·sat·ilgan | 3 |

### boshqarmasining → boşqarmasining  (my morpheme split, please verify: boşqar-ma-si-ning)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | boshqar·masining | 2 | boşqar·masining | 2 |
| Scratch, shared | boshqar·masining | 2 | boşqar·masining | 2 |
| Gemma 3 | bosh·q·arm·as·ining | 5 | boş·q·arm·as·ining | 5 |
| Qwen 2.5 | b·osh·q·arm·as·ining | 6 | boş·q·arm·as·ining | 5 |
| Llama 3.x | b·osh·q·arm·as·ining | 6 | boş·q·arm·as·ining | 5 |
| GPT-4o (o200k) | bosh·q·arm·as·ining | 5 | boş·q·arm·as·ining | 5 |

### oʻrganishmoqda → örganişmoqda  (my morpheme split, please verify: örgan-iş-moqda)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | oʻrganish·moqda | 2 | örganiş·moqda | 2 |
| Scratch, shared | oʻrganish·moqda | 2 | örganiş·moqda | 2 |
| Gemma 3 | o·ʻ·r·gan·ish·mo·qda | 7 | ör·gan·iş·mo·qda | 5 |
| Qwen 2.5 | o·ʻ·rgan·ish·mo·q·da | 7 | örg·ani·ş·mo·q·da | 6 |
| Llama 3.x | o·<byte>·<byte>·rgan·ish·mo·q·da | 8 | örg·ani·ş·mo·q·da | 6 |
| GPT-4o (o200k) | oʻ·r·gan·ish·moqda | 5 | örg·ani·ş·moqda | 4 |

### toʻgʻrilash → töğrilaş  (my morpheme split, please verify: töğri-la-ş)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | toʻgʻri·lash | 2 | töğri·laş | 2 |
| Scratch, shared | toʻgʻri·lash | 2 | töğri·laş | 2 |
| Gemma 3 | to·ʻ·g·ʻ·ril·ash | 6 | tö·ğ·r·ila·ş | 5 |
| Qwen 2.5 | to·ʻ·g·ʻ·ril·ash | 6 | tö·ğ·r·ila·ş | 5 |
| Llama 3.x | to·<byte>·<byte>·g·<byte>·<byte>·ril·ash | 8 | tö·ğ·r·ila·ş | 5 |
| GPT-4o (o200k) | to·ʻ·g·ʻ·ril·ash | 6 | tö·ğ·r·ila·ş | 5 |

### shaharlarimizda → şaharlarimizda  (my morpheme split, please verify: şahar-lar-imiz-da)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | shahar·larimizda | 2 | şahar·larimizda | 2 |
| Scratch, shared | shahar·larimizda | 2 | şahar·larimizda | 2 |
| Gemma 3 | shah·arlar·imiz·da | 4 | ş·ah·arlar·imiz·da | 5 |
| Qwen 2.5 | sh·ah·ar·lar·im·iz·da | 7 | ş·ah·ar·lar·im·iz·da | 7 |
| Llama 3.x | sh·ah·arlar·imiz·da | 5 | şah·arlar·imiz·da | 4 |
| GPT-4o (o200k) | sh·ahar·lar·imiz·da | 5 | ş·ahar·lar·imiz·da | 5 |

### kechikishlar → keçikişlar  (my morpheme split, please verify: keç-ik-iş-lar)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | kechi·kish·lar | 3 | keçi·kiş·lar | 3 |
| Scratch, shared | kechi·ki·shlar | 3 | keçi·ki·şlar | 3 |
| Gemma 3 | ke·chik·ish·lar | 4 | keç·iki·ş·lar | 4 |
| Qwen 2.5 | ke·ch·ik·ish·lar | 5 | ke·ç·iki·ş·lar | 5 |
| Llama 3.x | ke·ch·ik·ish·lar | 5 | ke·ç·iki·ş·lar | 5 |
| GPT-4o (o200k) | ke·ch·ik·ish·lar | 5 | keç·iki·ş·lar | 4 |

### yoʻlovchilarning → yölovçilarning  (my morpheme split, please verify: yöl-ovçi-lar-ning)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | yoʻlovchi·larning | 2 | yölovçi·larning | 2 |
| Scratch, shared | yoʻlovchi·larning | 2 | yölovçi·larning | 2 |
| Gemma 3 | yo·ʻ·lov·ch·ilar·ning | 6 | yö·lov·ç·ilar·ning | 5 |
| Qwen 2.5 | yo·ʻ·lov·ch·il·arning | 6 | yö·lov·ç·il·arning | 5 |
| Llama 3.x | yo·<byte>·<byte>·lov·ch·il·arning | 7 | yö·lov·ç·il·arning | 5 |
| GPT-4o (o200k) | yo·ʻ·lov·chil·arning | 5 | y·öl·ov·çil·arning | 5 |

### togʻlarida → toğlarida  (my morpheme split, please verify: toğ-lar-i-da)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | togʻ·larida | 2 | toğ·larida | 2 |
| Scratch, shared | togʻ·larida | 2 | toğ·larida | 2 |
| Gemma 3 | tog·ʻ·lar·ida | 4 | to·ğ·lar·ida | 4 |
| Qwen 2.5 | tog·ʻ·lar·ida | 4 | to·ğ·lar·ida | 4 |
| Llama 3.x | tog·<byte>·<byte>·lar·ida | 5 | to·ğ·lar·ida | 4 |
| GPT-4o (o200k) | tog·ʻ·lar·ida | 4 | to·ğ·lar·ida | 4 |

### qoʻshiqchilar → qöşiqçilar  (my morpheme split, please verify: qöşiq-çi-lar)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | qoʻshiq·chilar | 2 | qöşiq·çilar | 2 |
| Scratch, shared | qoʻshiq·chilar | 2 | qöşiq·çilar | 2 |
| Gemma 3 | qo·ʻ·sh·iq·ch·ilar | 6 | q·ö·ş·iq·ç·ilar | 6 |
| Qwen 2.5 | q·o·ʻ·sh·iq·ch·ilar | 7 | q·ö·ş·iq·ç·ilar | 6 |
| Llama 3.x | q·o·<byte>·<byte>·sh·iq·ch·ilar | 8 | q·ö·ş·iq·ç·ilar | 6 |
| GPT-4o (o200k) | qo·ʻ·sh·iq·chilar | 5 | q·ö·ş·iq·ç·ilar | 6 |

### ishonchsizlik → işonçsizlik  (my morpheme split, please verify: işon-ç-siz-lik)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | ishonch·sizlik | 2 | işonç·sizlik | 2 |
| Scratch, shared | ishonch·sizlik | 2 | işonç·sizlik | 2 |
| Gemma 3 | is·hon·chs·izlik | 4 | iş·on·ç·siz·lik | 5 |
| Qwen 2.5 | is·hon·chs·iz·lik | 5 | iş·on·ç·s·iz·lik | 6 |
| Llama 3.x | is·hon·chs·iz·lik | 5 | iş·on·ç·sizlik | 4 |
| GPT-4o (o200k) | is·hon·chs·izlik | 4 | iş·on·ç·s·izlik | 5 |

### choʻmilayotgan → çömilayotgan  (my morpheme split, please verify: çöm-il-ayotgan)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | choʻ·mi·layotgan | 3 | çö·mi·layotgan | 3 |
| Scratch, shared | choʻ·mi·layotgan | 3 | çö·mi·layotgan | 3 |
| Gemma 3 | cho·ʻ·mil·ay·ot·gan | 6 | çö·mil·ay·ot·gan | 5 |
| Qwen 2.5 | cho·ʻ·mil·ay·ot·gan | 6 | ç·ö·mil·ay·ot·gan | 6 |
| Llama 3.x | cho·<byte>·<byte>·mil·ay·ot·gan | 7 | ç·ö·mil·ay·ot·gan | 6 |
| GPT-4o (o200k) | cho·ʻ·mil·ayotgan | 4 | çö·mil·ayotgan | 3 |

### bogʻchasidagi → boğçasidagi  (my morpheme split, please verify: boğ-ça-si-da-gi)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | bogʻ·cha·sidagi | 3 | boğ·ça·sidagi | 3 |
| Scratch, shared | bogʻ·cha·sidagi | 3 | boğ·ça·sidagi | 3 |
| Gemma 3 | bog·ʻ·chas·idagi | 4 | bo·ğ·ças·idagi | 4 |
| Qwen 2.5 | bog·ʻ·chas·id·agi | 5 | bo·ğ·ças·id·agi | 5 |
| Llama 3.x | bog·<byte>·<byte>·chas·id·agi | 6 | boğ·ças·id·agi | 4 |
| GPT-4o (o200k) | bog·ʻ·chas·idagi | 4 | bo·ğ·ças·idagi | 4 |

### oʻylamasdan → öylamasdan  (my morpheme split, please verify: öyla-mas-dan)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | oʻyla·masdan | 2 | öyla·masdan | 2 |
| Scratch, shared | oʻy·lamasdan | 2 | öy·lamasdan | 2 |
| Gemma 3 | o·ʻ·yl·amas·dan | 5 | ö·yl·amas·dan | 4 |
| Qwen 2.5 | o·ʻ·yl·amas·dan | 5 | ö·yl·amas·dan | 4 |
| Llama 3.x | o·<byte>·<byte>·yl·amas·dan | 6 | ö·yl·amas·dan | 4 |
| GPT-4o (o200k) | oʻ·yl·amas·dan | 4 | ö·yl·amas·dan | 4 |

### soʻzlashuvchilar → sözlaşuvçilar  (my morpheme split, please verify: söz-la-ş-uvçi-lar)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | soʻz·lash·uvchilar | 3 | söz·laş·uvçilar | 3 |
| Scratch, shared | soʻz·lash·uvchilar | 3 | söz·laş·uvçilar | 3 |
| Gemma 3 | so·ʻ·z·lash·uv·ch·ilar | 7 | söz·laş·uv·ç·ilar | 5 |
| Qwen 2.5 | so·ʻ·z·lash·uv·ch·ilar | 7 | söz·laş·uv·ç·ilar | 5 |
| Llama 3.x | so·<byte>·<byte>·z·lash·uv·ch·ilar | 8 | söz·laş·uv·ç·ilar | 5 |
| GPT-4o (o200k) | so·ʻ·z·lash·uv·chilar | 6 | söz·laş·uv·ç·ilar | 5 |

## B. Most frequent long changed words in FLORES dev

### joylashgan → joylaşgan  (count: 21)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | joylashgan | 1 | joylaşgan | 1 |
| Scratch, shared | joylashgan | 1 | joylaşgan | 1 |
| Gemma 3 | joy·lash·gan | 3 | joy·laş·gan | 3 |
| Qwen 2.5 | joy·lash·gan | 3 | joy·laş·gan | 3 |
| Llama 3.x | joy·lash·gan | 3 | joy·laş·gan | 3 |
| GPT-4o (o200k) | joy·lash·gan | 3 | joy·laş·gan | 3 |

### koʻpincha → köpinça  (count: 20)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | koʻpincha | 1 | köpinça | 1 |
| Scratch, shared | koʻpincha | 1 | köpinça | 1 |
| Gemma 3 | ko·ʻ·pin·cha | 4 | kö·pin·ça | 3 |
| Qwen 2.5 | ko·ʻ·pin·cha | 4 | kö·pin·ça | 3 |
| Llama 3.x | ko·<byte>·<byte>·pin·cha | 5 | kö·pin·ça | 3 |
| GPT-4o (o200k) | koʻ·pin·cha | 3 | kö·pin·ça | 3 |

### qoʻshimcha → qöşimça  (count: 15)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | qoʻshimcha | 1 | qöşimça | 1 |
| Scratch, shared | qoʻshimcha | 1 | qöşimça | 1 |
| Gemma 3 | qo·ʻ·shim·cha | 4 | q·ö·şim·ça | 4 |
| Qwen 2.5 | q·o·ʻ·sh·im·cha | 6 | q·ö·şim·ça | 4 |
| Llama 3.x | q·o·<byte>·<byte>·sh·im·cha | 7 | q·ö·ş·im·ça | 5 |
| GPT-4o (o200k) | qo·ʻ·shim·cha | 4 | q·ö·şim·ça | 4 |

### shuningdek → şuningdek  (count: 11)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | shuningdek | 1 | şuningdek | 1 |
| Scratch, shared | shuningdek | 1 | şuningdek | 1 |
| Gemma 3 | sh·uning·dek | 3 | ş·uning·dek | 3 |
| Qwen 2.5 | sh·uning·dek | 3 | ş·uning·dek | 3 |
| Llama 3.x | sh·uning·dek | 3 | ş·uning·dek | 3 |
| GPT-4o (o200k) | sh·uningdek | 2 | ş·uningdek | 2 |

### oʻrganish → örganiş  (count: 10)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | oʻrganish | 1 | örganiş | 1 |
| Scratch, shared | oʻrganish | 1 | örganiş | 1 |
| Gemma 3 | o·ʻ·r·gan·ish | 5 | ör·gan·iş | 3 |
| Qwen 2.5 | o·ʻ·rgan·ish | 4 | örg·ani·ş | 3 |
| Llama 3.x | o·<byte>·<byte>·rgan·ish | 5 | örg·ani·ş | 3 |
| GPT-4o (o200k) | oʻ·r·gan·ish | 4 | örg·ani·ş | 3 |

### boʻlsangiz → bölsangiz  (count: 10)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | boʻlsangiz | 1 | bölsangiz | 1 |
| Scratch, shared | boʻlsangiz | 1 | bölsangiz | 1 |
| Gemma 3 | bo·ʻ·ls·ang·iz | 5 | bö·ls·ang·iz | 4 |
| Qwen 2.5 | bo·ʻ·ls·ang·iz | 5 | bö·ls·ang·iz | 4 |
| Llama 3.x | bo·<byte>·<byte>·ls·ang·iz | 6 | bö·ls·ang·iz | 4 |
| GPT-4o (o200k) | boʻ·ls·angiz | 3 | bö·ls·angiz | 3 |

### foydalanish → foydalaniş  (count: 10)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | foydalanish | 1 | foydalaniş | 1 |
| Scratch, shared | foydalanish | 1 | foydalaniş | 1 |
| Gemma 3 | foy·dal·anish | 3 | foy·dal·ani·ş | 4 |
| Qwen 2.5 | f·oy·d·alan·ish | 5 | f·oy·dal·ani·ş | 5 |
| Llama 3.x | f·oy·d·alan·ish | 5 | f·oy·dal·ani·ş | 5 |
| GPT-4o (o200k) | foydalan·ish | 2 | foy·dal·ani·ş | 4 |

### shunchaki → şunçaki  (count: 9)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | shunchaki | 1 | şunçaki | 1 |
| Scratch, shared | shunchaki | 1 | şunçaki | 1 |
| Gemma 3 | sh·unch·aki | 3 | ş·un·ç·aki | 4 |
| Qwen 2.5 | sh·unch·aki | 3 | ş·un·ç·aki | 4 |
| Llama 3.x | sh·unch·aki | 3 | şun·ç·aki | 3 |
| GPT-4o (o200k) | sh·unch·aki | 3 | ş·un·ç·aki | 4 |

### yorugʻlik → yoruğlik  (count: 8)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | yorugʻlik | 1 | yoruğlik | 1 |
| Scratch, shared | yorugʻlik | 1 | yoruğlik | 1 |
| Gemma 3 | y·or·ug·ʻ·lik | 5 | y·or·uğ·lik | 4 |
| Qwen 2.5 | y·or·ug·ʻ·lik | 5 | y·oru·ğ·lik | 4 |
| Llama 3.x | y·or·ug·<byte>·<byte>·lik | 6 | y·oru·ğ·lik | 4 |
| GPT-4o (o200k) | yor·ug·ʻ·lik | 4 | y·oru·ğ·lik | 4 |

### oʻrtasidagi → örtasidagi  (count: 7)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | oʻrtasidagi | 1 | örtasidagi | 1 |
| Scratch, shared | oʻrtasidagi | 1 | örtasidagi | 1 |
| Gemma 3 | o·ʻ·rt·as·idagi | 5 | ört·as·idagi | 3 |
| Qwen 2.5 | o·ʻ·rt·as·id·agi | 6 | ö·rt·as·id·agi | 5 |
| Llama 3.x | o·<byte>·<byte>·rt·as·id·agi | 7 | ört·as·id·agi | 4 |
| GPT-4o (o200k) | oʻ·rt·as·idagi | 4 | ört·as·idagi | 3 |

### koʻrsatadi → körsatadi  (count: 7)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | koʻrsatadi | 1 | körsatadi | 1 |
| Scratch, shared | koʻrsatadi | 1 | körsatadi | 1 |
| Gemma 3 | ko·ʻ·rs·at·adi | 5 | kör·sat·adi | 3 |
| Qwen 2.5 | ko·ʻ·rs·at·adi | 5 | kö·rs·at·adi | 4 |
| Llama 3.x | ko·<byte>·<byte>·rs·at·adi | 6 | kö·rs·at·adi | 4 |
| GPT-4o (o200k) | koʻ·rsat·adi | 3 | kör·sat·adi | 3 |

### boʻlmagan → bölmagan  (count: 7)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | boʻlmagan | 1 | bölmagan | 1 |
| Scratch, shared | boʻlmagan | 1 | bölmagan | 1 |
| Gemma 3 | bo·ʻ·l·mag·an | 5 | böl·mag·an | 3 |
| Qwen 2.5 | bo·ʻ·lm·agan | 4 | bö·lm·agan | 3 |
| Llama 3.x | bo·<byte>·<byte>·lm·agan | 5 | bö·lm·agan | 3 |
| GPT-4o (o200k) | boʻ·l·magan | 3 | böl·magan | 2 |

### oʻzlarining → özlarining  (count: 6)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | oʻzlarining | 1 | özlarining | 1 |
| Scratch, shared | oʻzlarining | 1 | özlarining | 1 |
| Gemma 3 | o·ʻ·z·lar·ining | 5 | öz·lar·ining | 3 |
| Qwen 2.5 | o·ʻ·z·lar·ining | 5 | öz·lar·ining | 3 |
| Llama 3.x | o·<byte>·<byte>·z·lar·ining | 6 | öz·lar·ining | 3 |
| GPT-4o (o200k) | oʻ·z·lar·ining | 4 | öz·lar·ining | 3 |

### toʻgʻrisida → töğrisida  (count: 6)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | toʻgʻrisida | 1 | töğrisida | 1 |
| Scratch, shared | toʻgʻrisida | 1 | töğrisida | 1 |
| Gemma 3 | to·ʻ·g·ʻ·ris·ida | 6 | tö·ğ·ris·ida | 4 |
| Qwen 2.5 | to·ʻ·g·ʻ·ris·ida | 6 | tö·ğ·ris·ida | 4 |
| Llama 3.x | to·<byte>·<byte>·g·<byte>·<byte>·ris·ida | 8 | tö·ğ·ris·ida | 4 |
| GPT-4o (o200k) | to·ʻ·g·ʻ·ris·ida | 6 | tö·ğ·ris·ida | 4 |

### toʻgʻrisidagi → töğrisidagi  (count: 6)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | toʻgʻrisidagi | 1 | töğrisidagi | 1 |
| Scratch, shared | toʻgʻrisidagi | 1 | töğrisidagi | 1 |
| Gemma 3 | to·ʻ·g·ʻ·ris·idagi | 6 | tö·ğ·ris·idagi | 4 |
| Qwen 2.5 | to·ʻ·g·ʻ·ris·id·agi | 7 | tö·ğ·ris·id·agi | 5 |
| Llama 3.x | to·<byte>·<byte>·g·<byte>·<byte>·ris·id·agi | 9 | tö·ğ·ris·id·agi | 5 |
| GPT-4o (o200k) | to·ʻ·g·ʻ·ris·idagi | 6 | tö·ğ·ris·idagi | 4 |

### yaxshiroq → yaxşiroq  (count: 6)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | yaxshiroq | 1 | yaxşiroq | 1 |
| Scratch, shared | yaxshiroq | 1 | yaxşiroq | 1 |
| Gemma 3 | yax·shiro·q | 3 | yax·ş·iro·q | 4 |
| Qwen 2.5 | y·ax·sh·iro·q | 5 | y·ax·ş·iro·q | 5 |
| Llama 3.x | y·ax·sh·iro·q | 5 | y·ax·ş·iro·q | 5 |
| GPT-4o (o200k) | yax·sh·iro·q | 4 | yax·ş·iro·q | 4 |

### boʻladigan → böladigan  (count: 6)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | boʻladigan | 1 | böladigan | 1 |
| Scratch, shared | boʻladigan | 1 | böladigan | 1 |
| Gemma 3 | bo·ʻ·lad·igan | 4 | bö·lad·igan | 3 |
| Qwen 2.5 | bo·ʻ·lad·igan | 4 | bö·lad·igan | 3 |
| Llama 3.x | bo·<byte>·<byte>·lad·igan | 5 | bö·lad·igan | 3 |
| GPT-4o (o200k) | boʻ·lad·igan | 3 | bö·lad·igan | 3 |

### cheklangan → çeklangan  (count: 6)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | cheklangan | 1 | çeklangan | 1 |
| Scratch, shared | cheklangan | 1 | çeklangan | 1 |
| Gemma 3 | che·kl·angan | 3 | çek·langan | 2 |
| Qwen 2.5 | che·k·lang·an | 4 | çek·lang·an | 3 |
| Llama 3.x | che·k·lang·an | 4 | çek·lang·an | 3 |
| GPT-4o (o200k) | che·kl·angan | 3 | çek·langan | 2 |

### boshqacha → boşqaça  (count: 6)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | boshqacha | 1 | boşqaça | 1 |
| Scratch, shared | boshqacha | 1 | boşqaça | 1 |
| Gemma 3 | bosh·q·acha | 3 | boş·qa·ça | 3 |
| Qwen 2.5 | b·osh·q·acha | 4 | boş·qa·ça | 3 |
| Llama 3.x | b·osh·q·acha | 4 | boş·qa·ça | 3 |
| GPT-4o (o200k) | bosh·q·acha | 3 | boş·qa·ça | 3 |

### tushunish → tuşuniş  (count: 6)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | tushunish | 1 | tuşuniş | 1 |
| Scratch, shared | tushunish | 1 | tuşuniş | 1 |
| Gemma 3 | t·ush·un·ish | 4 | tu·ş·uni·ş | 4 |
| Qwen 2.5 | t·ush·un·ish | 4 | tu·ş·uni·ş | 4 |
| Llama 3.x | t·ush·un·ish | 4 | tu·ş·uni·ş | 4 |
| GPT-4o (o200k) | tush·un·ish | 3 | tu·ş·uni·ş | 4 |

### aytishicha → aytişiça  (count: 5)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | aytishicha | 1 | aytişiça | 1 |
| Scratch, shared | aytishicha | 1 | aytişiça | 1 |
| Gemma 3 | a·yt·ish·icha | 4 | a·yt·iş·iça | 4 |
| Qwen 2.5 | a·yt·ish·icha | 4 | ay·ti·şi·ça | 4 |
| Llama 3.x | a·yt·ish·icha | 4 | ay·ti·şi·ça | 4 |
| GPT-4o (o200k) | ay·t·ish·icha | 4 | ay·ti·şi·ça | 4 |

### chiqarilgan → çiqarilgan  (count: 5)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | chiqarilgan | 1 | çiqarilgan | 1 |
| Scratch, shared | chiqarilgan | 1 | çiqarilgan | 1 |
| Gemma 3 | chiqar·ilgan | 2 | ç·iq·ar·ilgan | 4 |
| Qwen 2.5 | ch·iq·ar·il·gan | 5 | ç·iq·ar·il·gan | 5 |
| Llama 3.x | ch·iq·ar·il·gan | 5 | ç·iq·ar·il·gan | 5 |
| GPT-4o (o200k) | chiqar·ilgan | 2 | ç·i·qar·ilgan | 4 |

### yetarlicha → yetarliça  (count: 5)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | yetarlicha | 1 | yetarliça | 1 |
| Scratch, shared | yetarli·cha | 2 | yetarli·ça | 2 |
| Gemma 3 | yet·arl·icha | 3 | yet·arli·ça | 3 |
| Qwen 2.5 | yet·ar·lic·ha | 4 | yet·ar·li·ça | 4 |
| Llama 3.x | yet·ar·lic·ha | 4 | yet·ar·li·ça | 4 |
| GPT-4o (o200k) | yet·ar·lic·ha | 4 | yet·ar·li·ça | 4 |

### oʻzgarishlar → özgarişlar  (count: 5)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | oʻzgarishlar | 1 | özgarişlar | 1 |
| Scratch, shared | oʻzgarishlar | 1 | özgarişlar | 1 |
| Gemma 3 | o·ʻ·z·gar·ish·lar | 6 | öz·g·ariş·lar | 4 |
| Qwen 2.5 | o·ʻ·z·gar·ish·lar | 6 | öz·g·ari·ş·lar | 5 |
| Llama 3.x | o·<byte>·<byte>·z·gar·ish·lar | 7 | özg·ari·ş·lar | 4 |
| GPT-4o (o200k) | oʻ·z·gar·ish·lar | 5 | özg·ariş·lar | 3 |

### tashkilot → taşkilot  (count: 5)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | tashkilot | 1 | taşkilot | 1 |
| Scratch, shared | tashkilot | 1 | taşkilot | 1 |
| Gemma 3 | tash·kil·ot | 3 | taş·kil·ot | 3 |
| Qwen 2.5 | t·ash·k·ilot | 4 | ta·ş·k·ilot | 4 |
| Llama 3.x | t·ash·k·ilot | 4 | taş·k·ilot | 3 |
| GPT-4o (o200k) | tashkil·ot | 2 | taş·kil·ot | 3 |

### ataluvchi → ataluvçi  (count: 5)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | at·al·uvchi | 3 | at·al·uvçi | 3 |
| Scratch, shared | at·al·uvchi | 3 | at·al·uvçi | 3 |
| Gemma 3 | at·al·uv·chi | 4 | at·al·uv·çi | 4 |
| Qwen 2.5 | at·al·uv·chi | 4 | at·al·uv·çi | 4 |
| Llama 3.x | at·al·uv·chi | 4 | at·al·uv·çi | 4 |
| GPT-4o (o200k) | atal·uvchi | 2 | atal·uv·çi | 3 |

### koʻpchilik → köpçilik  (count: 5)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | koʻpchilik | 1 | köpçilik | 1 |
| Scratch, shared | koʻpchilik | 1 | köpçilik | 1 |
| Gemma 3 | ko·ʻ·pch·ilik | 4 | kö·p·ç·ilik | 4 |
| Qwen 2.5 | ko·ʻ·pch·ilik | 4 | kö·p·ç·ilik | 4 |
| Llama 3.x | ko·<byte>·<byte>·pch·ilik | 5 | kö·p·ç·ilik | 4 |
| GPT-4o (o200k) | koʻ·pch·ilik | 3 | köp·çilik | 2 |

### boʻlishiga → bölişiga  (count: 5)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | boʻlishiga | 1 | bölişiga | 1 |
| Scratch, shared | boʻlishiga | 1 | bölişiga | 1 |
| Gemma 3 | bo·ʻ·lish·iga | 4 | bö·li·ş·iga | 4 |
| Qwen 2.5 | bo·ʻ·lish·iga | 4 | bö·li·ş·iga | 4 |
| Llama 3.x | bo·<byte>·<byte>·lish·iga | 5 | bö·li·ş·iga | 4 |
| GPT-4o (o200k) | boʻ·lish·iga | 3 | bö·li·ş·iga | 4 |

### tashqarida → taşqarida  (count: 5)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | tashqarida | 1 | taşqarida | 1 |
| Scratch, shared | tashqarida | 1 | taşqarida | 1 |
| Gemma 3 | tash·qar·ida | 3 | taş·qar·ida | 3 |
| Qwen 2.5 | t·ash·q·ar·ida | 5 | ta·ş·q·ar·ida | 5 |
| Llama 3.x | t·ash·q·ar·ida | 5 | taş·q·ar·ida | 4 |
| GPT-4o (o200k) | tash·qar·ida | 3 | taş·qar·ida | 3 |

### qoʻngʻiroq → qönğiroq  (count: 5)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | qoʻngʻiroq | 1 | qönğiroq | 1 |
| Scratch, shared | qoʻngʻiroq | 1 | qönğiroq | 1 |
| Gemma 3 | qo·ʻ·ng·ʻ·iro·q | 6 | q·ön·ğ·iro·q | 5 |
| Qwen 2.5 | q·o·ʻ·ng·ʻ·iro·q | 7 | q·ön·ğ·iro·q | 5 |
| Llama 3.x | q·o·<byte>·<byte>·ng·<byte>·<byte>·iro·q | 9 | q·ön·ğ·iro·q | 5 |
| GPT-4o (o200k) | qo·ʻ·ng·ʻ·iro·q | 6 | q·ön·ğ·iro·q | 5 |

### chiqarish → çiqariş  (count: 4)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | chiqarish | 1 | çiqariş | 1 |
| Scratch, shared | chiqarish | 1 | çiqariş | 1 |
| Gemma 3 | chiqar·ish | 2 | ç·iq·ariş | 3 |
| Qwen 2.5 | ch·iq·ar·ish | 4 | ç·iq·ari·ş | 4 |
| Llama 3.x | ch·iq·ar·ish | 4 | ç·iq·ari·ş | 4 |
| GPT-4o (o200k) | chiqar·ish | 2 | ç·iq·ariş | 3 |

### boshlandi → boşlandi  (count: 4)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | boshlandi | 1 | boşlandi | 1 |
| Scratch, shared | boshlandi | 1 | boşlandi | 1 |
| Gemma 3 | bosh·landi | 2 | boş·landi | 2 |
| Qwen 2.5 | b·osh·land·i | 4 | boş·land·i | 3 |
| Llama 3.x | b·osh·land·i | 4 | boş·land·i | 3 |
| GPT-4o (o200k) | bosh·landi | 2 | boş·landi | 2 |

### oʻtkazilgan → ötkazilgan  (count: 4)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | oʻtkazilgan | 1 | ötkazilgan | 1 |
| Scratch, shared | oʻtkazilgan | 1 | ötkazilgan | 1 |
| Gemma 3 | o·ʻ·tk·az·ilgan | 5 | ö·tk·az·ilgan | 4 |
| Qwen 2.5 | o·ʻ·tk·az·il·gan | 6 | ö·tk·az·il·gan | 5 |
| Llama 3.x | o·<byte>·<byte>·tk·az·il·gan | 7 | ö·tk·az·il·gan | 5 |
| GPT-4o (o200k) | oʻ·tk·az·ilgan | 4 | ö·tk·az·ilgan | 4 |

### qoʻshilgan → qöşilgan  (count: 4)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | qoʻshilgan | 1 | qöşilgan | 1 |
| Scratch, shared | qoʻshilgan | 1 | qöşilgan | 1 |
| Gemma 3 | qo·ʻ·sh·ilgan | 4 | q·ö·ş·ilgan | 4 |
| Qwen 2.5 | q·o·ʻ·sh·il·gan | 6 | q·ö·ş·il·gan | 5 |
| Llama 3.x | q·o·<byte>·<byte>·sh·il·gan | 7 | q·ö·ş·il·gan | 5 |
| GPT-4o (o200k) | qo·ʻ·sh·ilgan | 4 | q·ö·ş·ilgan | 4 |

### shahridagi → şahridagi  (count: 4)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | shahridagi | 1 | şahridagi | 1 |
| Scratch, shared | shahridagi | 1 | şahridagi | 1 |
| Gemma 3 | shah·rid·agi | 3 | ş·ah·rid·agi | 4 |
| Qwen 2.5 | sh·ah·rid·agi | 4 | ş·ah·rid·agi | 4 |
| Llama 3.x | sh·ah·rid·agi | 4 | şah·rid·agi | 3 |
| GPT-4o (o200k) | sh·ahr·idagi | 3 | ş·ahr·idagi | 3 |

### soʻzlariga → sözlariga  (count: 4)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | soʻzlariga | 1 | sözlariga | 1 |
| Scratch, shared | soʻzlariga | 1 | sözlariga | 1 |
| Gemma 3 | so·ʻ·z·lar·iga | 5 | söz·lar·iga | 3 |
| Qwen 2.5 | so·ʻ·z·lar·iga | 5 | söz·lar·iga | 3 |
| Llama 3.x | so·<byte>·<byte>·z·lar·iga | 6 | söz·lar·iga | 3 |
| GPT-4o (o200k) | so·ʻ·z·lariga | 4 | söz·lariga | 2 |

### koʻpchiligi → köpçiligi  (count: 4)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | koʻpchiligi | 1 | köpçiligi | 1 |
| Scratch, shared | koʻpchiligi | 1 | köpçiligi | 1 |
| Gemma 3 | ko·ʻ·p·chil·igi | 5 | kö·p·ç·il·igi | 5 |
| Qwen 2.5 | ko·ʻ·pch·il·igi | 5 | kö·p·ç·il·igi | 5 |
| Llama 3.x | ko·<byte>·<byte>·pch·il·igi | 6 | kö·p·ç·il·igi | 5 |
| GPT-4o (o200k) | koʻ·pch·il·igi | 4 | köp·çiligi | 2 |

### anglatuvchi → anglatuvçi  (count: 4)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | anglat·uvchi | 2 | anglat·uvçi | 2 |
| Scratch, shared | anglat·uvchi | 2 | anglat·uvçi | 2 |
| Gemma 3 | ang·lat·uv·chi | 4 | ang·lat·uv·çi | 4 |
| Qwen 2.5 | ang·lat·uv·chi | 4 | ang·lat·uv·çi | 4 |
| Llama 3.x | ang·lat·uv·chi | 4 | ang·lat·uv·çi | 4 |
| GPT-4o (o200k) | angl·atu·v·chi | 4 | angl·atu·v·çi | 4 |

### oʻxshaydi → öxşaydi  (count: 4)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | oʻxshaydi | 1 | öxşaydi | 1 |
| Scratch, shared | oʻxshaydi | 1 | öxşaydi | 1 |
| Gemma 3 | o·ʻ·x·shay·di | 5 | ö·x·ş·ay·di | 5 |
| Qwen 2.5 | o·ʻ·x·sh·ay·di | 6 | ö·x·ş·ay·di | 5 |
| Llama 3.x | o·<byte>·<byte>·x·sh·ay·di | 7 | ö·x·ş·ay·di | 5 |
| GPT-4o (o200k) | oʻ·x·shay·di | 4 | ö·x·ş·aydi | 4 |

### oʻzlarini → özlarini  (count: 4)

| tokenizer | old pieces | n | new pieces | n |
|:--|:--|--:|:--|--:|
| Scratch, separate | oʻzlarini | 1 | özlarini | 1 |
| Scratch, shared | oʻzlarini | 1 | özlarini | 1 |
| Gemma 3 | o·ʻ·z·larini | 4 | öz·larini | 2 |
| Qwen 2.5 | o·ʻ·z·lar·ini | 5 | öz·lar·ini | 3 |
| Llama 3.x | o·<byte>·<byte>·z·lar·ini | 6 | öz·lar·ini | 3 |
| GPT-4o (o200k) | oʻ·z·larini | 3 | öz·larini | 2 |

## Totals over all words above

| tokenizer | old pieces | new pieces | change |
|:--|--:|--:|--:|
| Scratch, separate | 83 | 83 | +0.0% |
| Scratch, shared | 85 | 85 | +0.0% |
| Gemma 3 | 266 | 238 | -10.5% |
| Qwen 2.5 | 310 | 268 | -13.5% |
| Llama 3.x | 346 | 257 | -25.7% |
| GPT-4o (o200k) | 229 | 220 | -3.9% |
