# Original multilingual music prompts and short lyrics

**Use:** copy the English music-style caption into the Venice `prompt` field; put the sectioned native lyrics in `lyrics_prompt` **only for models whose live `model_spec` declares `supports_lyrics=true`**. For other models, put a labeled `Lyrics:` block after the style description inside `prompt`. These are **illustrative original micro-lyrics**, not native-reviewed or rendered samples. Have a fluent reviewer check phonetics, idiom and grammar before publishing. Structural tags remain in English. `gu` is explicitly experimental, not a verified language capability for the music models listed.

## 1. English (`en`)

**Style:** `Original cheerful English-language children's chamber pop, 110 BPM, G major; warm clear alto, mallet marimba, plucked strings, light shakers, repeated short chorus, gentle resolved ending.`

```text
[Verse 1]
Little lantern, light the way
Show us wonders of the day
[Chorus]
Step by step, we're on our way
Find a little joy today
```

## 2. Spanish (`es`) — Latin American Spanish

**Style:** `Original Latin American Spanish-language acoustic pop, 108 BPM, G major, bright nylon guitar, warm bass and subtle handclaps, female alto with natural Latin American Spanish diction; sunny and playful.`

```text
[Verse 1]
Sale el sol sobre el jardín
Un camino espera por fin
[Chorus]
Vamos juntos a explorar
Mil historias por contar
```

## 3. Portuguese (`pt`) — Brazilian Portuguese

**Style:** `Original Brazilian Portuguese-language gentle pop-bossa, 102 BPM, C major, nylon guitar, airy flute, soft pandeiro, clear light baritone with natural Brazilian Portuguese pronunciation; relaxed rhythmic chorus.`

```text
[Verse 1]
O sol chegou devagar
Uma história vai começar
[Chorus]
Vem comigo descobrir
Um novo mundo a sorrir
```

## 4. French (`fr`)

**Style:** `Original French-language whimsical acoustic folk, 96 BPM, D major, fingerpicked guitar, celesta and brushed drums, intimate gentle mezzo lead with natural sung French diction; clear vowels.`

```text
[Verse 1]
Le jour s'éveille doucement
Le vent nous guide en chantant
[Chorus]
Viens, on part découvrir
Des étoiles et des sourires
```

## 5. German (`de`)

**Style:** `Original German-language friendly indie folk, 106 BPM, G major, acoustic guitar, pizzicato strings and handclaps, clear warm mezzo with natural Standard German pronunciation, short syllabic phrases.`

```text
[Verse 1]
Morgens scheint ein heller Stern
Neue Wege sind nicht fern
[Chorus]
Komm, wir gehen Hand in Hand
Durch ein neues Wunderland
```

## 6. Hindi (`hi`) — Devanagari

**Style:** `Original Hindi-language gentle folk-pop, 104 BPM, G major, bansuri lead, light dholak, acoustic guitar, warm articulate female lead with natural Hindi pronunciation; easy call-and-response chorus.`

```text
[Verse 1]
सुबह की किरणें आईं
नई कहानी संग लाई
[Chorus]
चलो, चलो, साथ चलो
सपनों की राह पर चलो
```

**Caution:** watch schwa timing and retroflex articulation. Do not translate names automatically.

## 7. Bengali (`bn`) — বাংলা

**Style:** `Original Bengali-language acoustic folk-pop, 94 BPM, warm guitar, bamboo flute and soft hand percussion; natural Bengali vowels, short phrases, gently lilting rhythm and repeated refrain.`

```text
[Verse 1]
নতুন ভোরে আলো আসে
ছোট্ট পাখি গান গেয়ে হাসে
[Chorus]
চলো চলো হাতটি ধরি
স্বপ্ন নিয়ে পথটা পাড়ি
```

**Caution:** ask a Bengali speaker to approve singing diction and phrasing.

## 8. Gujarati (`gu`) — ગુજરાતી, EXPERIMENTAL

**Style:** `Experimental original Gujarati-language gentle folk-pop song, 96 BPM, harmonium, acoustic guitar, soft dholak, simple catchy refrain; natural Gujarati diction, short short lyrical lines, no translations or English filler. Native-speaker QA essential.`

```text
[Verse 1]
નવો સૂરજ ઊગ્યો આજે
હસતું આકાશ ગાયે આજે
[Chorus]
ચાલો ચાલો સાથે જઈએ
સપનાના રંગો લઈએ
```

**IMPORTANT:** Gujarati is **not on ACE-Step's published `VALID_LANGUAGES` list** and is **not in Venice's eight-language list for Lyria 3 Pro**. Do not claim the model will reliably sing these words; run an experimental test and get a native reviewer, or choose an instrumental soundtrack instead.

## 9. Mandarin Chinese (`zh`) — 简体中文

**Style:** `Original Mandarin Chinese-language bright acoustic city pop, 102 BPM, major key, electric piano, plucked strings, soft electronic drums; clear standard Mandarin sung lyrics, simple repetitive hook, warm production.`

```text
[Verse 1]
清晨的光照进窗
小小梦想在发亮
[Chorus]
一起走 向前方
把快乐轻轻唱
```

**Caution:** lexical tones and musical pitch can interact; validate with a native Mandarin listener.

## 10. Japanese (`ja`) — 日本語

**Style:** `Original Japanese-language gentle city pop, 106 BPM, electric piano, round synth bass and light guitar, clear soft female vocals, naturally timed Japanese mora, delicate chorus, clean modern mix.`

```text
[Verse 1]
朝の光がひろがる
小さな夢が目をさます
[Chorus]
いっしょに行こう
未来へ行こう
```

**Caution:** count mora units, not only written characters.

## 11. Korean (`ko`) — 한국어

**Style:** `Original Korean-language upbeat gentle indie pop, 110 BPM, light piano, acoustic guitar, dry clap and warm bass; clean Korean diction, simple syllabic hook, relaxed bright vocal delivery.`

```text
[Verse 1]
아침 햇살 반짝여
작은 꿈이 피어나
[Chorus]
우리 함께 걸어가
새로운 길을 찾아가
```

**Caution:** test assimilation and clipped consonant endings.

## 12. Arabic (`ar`) — Modern Standard Arabic

**Style:** `Original Modern Standard Arabic-language warm folk-pop, 92 BPM, oud and qanun melodic exchange, gentle frame drum, intimate clear mezzo voice, naturally articulated Arabic syllables, short call-response chorus.`

```text
[Verse 1]
أشرقت شمس الصباح
وانفتح باب النجاح
[Chorus]
هيا نمضي للأمام
نرسم الحلم بسلام
```

**Caution:** dialect and diacritics matter; inspect right-to-left rendering and natural meter.

## 13. Tamil (`ta`) — தமிழ்

**Style:** `Original Tamil-language soft acoustic children's melody, 96 BPM, veena-like plucked lead, gentle flute and hand percussion, clear warm voice with natural Tamil pronunciation, spacious phrasing and repeated chorus.`

```text
[Verse 1]
காலை ஒளி வந்ததே
புது கனவு தந்ததே
[Chorus]
வா வா நாம் போகலாம்
புது பாதை காணலாம்
```

**Caution:** avoid overloading melismatic notes on long agglutinated words.

## 14. Telugu (`te`) — తెలుగు

**Style:** `Original Telugu-language gentle storybook folk-pop, 98 BPM, bamboo flute, acoustic guitar and light mridangam-like hand rhythm; clear tender lead vocal and short easy-to-follow Telugu phrases.`

```text
[Verse 1]
ఉదయమే వెలుగొచ్చింది
కొత్త కథ మొదలైంది
[Chorus]
రా రా మనం వెళ్దాం
కొత్త లోకం చూద్దాం
```

**Caution:** a native speaker should verify style, inflections and song meter.

## 15. Bilingual Hindi + English (`hi` + `en`)

**Style:** `Original bilingual Hindi-English folk-pop for children, 106 BPM, bansuri, guitar, shakers, one warm lead voice; verse in natural Hindi, chorus in clear English, preserve languages exactly as written.`

```text
[Verse 1]
नन्हे कदम आगे बढ़ें
नई दिशा में सपने उड़ें
[Chorus]
We can go, we can grow
Follow where the bright stars glow
```

## 16. Bilingual Spanish + English (`es` + `en`)

**Style:** `Original bilingual Spanish-English acoustic dance-pop, 112 BPM, nylon guitar, marimba, claps, clean warm lead; Spanish verse then English chorus with clear natural transitions.`

```text
[Verse 1]
Hoy empieza la aventura
Con amigos y ternura
[Chorus]
Here we go, a brand new day
Side by side we'll find our way
```

## Example adaptations

- 20–30s story *jingle*: intro 2–3s, 2-line verse, 2-line repeated chorus, quick resolved end. Use no more than ~25–35 sung words depending on meter.
- 60s **theme song**: intro ~5s, two brief verses or repeated chorus, one motif throughout.
- 90–180s original **film cue**: prefer a recurring instrumental motif; for vocals, use only when story/lyrics require them and leave space for dialogue.

Model-independent musical instructions can remain in English even when sung words are in non-Latin scripts. This is a starting practice, **not an absolute scientific rule**; evaluate per model and language.
