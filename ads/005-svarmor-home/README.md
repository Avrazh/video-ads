# 005 – Svärmor: "Vad är det som doftar här?"

| | |
|---|---|
| **Status** | v1 klar (befintliga bilder + Avraz paketvideor, Elins röst) – kan förbättras med klipp B–E |
| **Produkt** | HOME (Fresh Cucumber) – soffor, kuddar, gardiner |
| **Målgrupp** | Har gäster hemma, 28–55 |
| **Plattform & format** | TikTok/Reels 9:16, ca 35–40 s (följer förlagan) |
| **Mål** | Viral spridning → köp |
| **Förlaga** | Mother's Earth "My mother-in-law came to visit…" (58 s) – samma struktur, eget manus och egna bilder |

## Koncept
Berättelse-hook med ett citat: svärmor kommer på besök och frågar vad det är som doftar. Doften beskrivs med en ny bild varannan sekund – och vad den *inte* är (ingen tung parfym man måste vädra ut). Hon trodde att man storstädat – men man hade bara sprayat soffan. Produkten avslöjas först efter nyfikenheten. Avslutas med pengarna-tillbaka-garantin.

## Varför den kan spridas
- **Citat-hook:** man vet inte om det luktar gott eller illa → stannar.
- **Igenkänning + humor:** svärmor som kommenterar hemmet, "hon trodde jag hade storstädat".
- **Sinnesbilder:** man nästan känner doften.
- **Garantin** tar bort risken att prova.

## Röst (ElevenLabs) – klistra in hela texten på en gång
Följer förlagan rad för rad (Avraz önskemål). Peter (som 004) eller Avraz själv. Hastighet 1,0–1,05, stabilitet 40–45, likhet 75, stil 0–15. Ca 35–40 s.
```
Min svärmor kom på besök, och hon sa… vad är det för doft jag känner?
Det doftar friskt… lite som färsk gurka… lite som nytvättat.
Inte sött, inte tungt… inte den där starka parfymdoften man får när man har sprayat lite för mycket, och sen får ha fönstret öppet resten av dagen.
Det är en doft som stannar en stund… och sen försvinner den lugnt.
Som att någon har städat.
Men du behöver inte gissa vad det är… det är Reset Home.
Ett svenskt familjeföretag.
Du sprayar på soffan, kuddarna och gardinerna… och Reset Home tar bort dålig lukt – och fräschar upp.
Doften heter Fresh Cucumber.
Och för kläderna, sängen och skorna finns Wear, Night och Move.
Prova Reset Home… och om den inte doftar som jag just beskrev, får du pengarna tillbaka.
```
- Om "Reset Home" får svenskt uttal: generera om raderna med `Ri-sett Hååm`.
- Förlagan säger "i trettio dagar" – lägg till det i sista raden bara om villkoret stämmer.
- Skillnader mot förlagan: inget antal kunder (siffror saknas), och "starka parfymdoften" i stället för "kemiska" (vi påstår inget om andras produkter eller att vår är kemikaliefri).

## Klippschema mot rösten (`reset-005-elin-snabbare.mp3`, 51 s)
✅ = finns · 🎬 = behöver genereras (prompt nedan)

| Tid (s) | Röst | Bild |
|---|---|---|
| 0,0–2,8 | Min svärmor kom på besök och hon sa… | 🎬 **A** svärmor kliver in genom dörren (HOOK) |
| 2,8–4,8 | Vad är det för doft jag känner? | 🎬 **A** forts. – hon stannar och sniffar i luften |
| 4,8–6,5 | Det doftar friskt… | ✅ `ai-home-vattendroppar.jpg` |
| 6,5–9,0 | lite som färsk gurka… | 🎬 **B** gurka skivas |
| 9,0–11,1 | lite som nytvättat. | 🎬 **C** lakan skakas ut (reserv ✅ `ai-night-hotellsang.jpg`) |
| 11,1–13,7 | Inte sött, inte tungt… | ✅ `ai-home-vardagsrum.jpg` |
| 13,7–17,8 | …starka parfymdoften när man sprayat för mycket… | 🎬 **D** någon sprayar för mycket rumsdoft |
| 17,8–20,7 | …fönstret öppet resten av dagen. | 🎬 **E** fönster öppnas, gardin fladdrar |
| 20,7–25,0 | En doft som stannar en stund… och sen försvinner lugnt. | ✅ `ai-home-kudde-narbild.jpg` → `ai-home-soffa.jpg` |
| 25,0–26,7 | Som att någon har städat. | 🎬 **F** svärmor stryker handen över soffan och ler |
| 26,7–30,7 | Men du behöver inte gissa… Det är Reset Home. | ✅ `ai-home-sten-svensk-flagga.jpg` (avslöjandet) |
| 30,7–32,7 | Ett svenskt familjeföretag. | ✅ Avraz selfie med Reset-paketet (Drive 20261007_153231) |
| 32,7–35,7 | Du sprayar på soffan, kuddarna och gardinerna… | 🎬 **G** HOME sprayas på soffa (reserv ✅ `ai-home-hand-sprayar-kudde.jpg`) |
| 35,7–38,8 | …Reset Home tar bort dålig lukt och fräschar upp. | ✅ `ai-home-golden-i-soffan.jpg` / `ai-home-hund-i-soffan.jpg` |
| 38,8–41,1 | Doften heter Fresh Cucumber. | 🎬 **B** gurka (andra delen av klippet) |
| 41,1–45,7 | För kläderna, sängen och skorna finns Wear, Night och Move. | ✅ WEAR-, NIGHT-, MOVE-bilder (ett snabbt byte per namn) |
| 45,7–47,2 | Prova Reset Home… | ✅ dörren öppnas – paketet ligger på hallgolvet (Drive 20261007_152551) |
| 47,2–51,0 | …om den inte doftar som jag beskrev, får du pengarna tillbaka. | ✅ Avraz ler med paketet (153231) → slutbild |

## OpenArt – att generera (9:16, minst 720p, 5–8 s, ingen text)
Seedream för startbild → videomodell för rörelse. 2–3 varianter av A (hooken).

**A – (behövs inte – förlagan visar bara ett fint hem, ingen svärmor)**
- Seedream: *Vertical 9:16 realistic smartphone photo, bright Scandinavian apartment hallway, front door open, a stylish woman in her early 60s with short grey hair and a camel coat stepping inside, natural daylight, warm and homey, no text, no logos.*
- Video: *She steps in, stops, lifts her chin and sniffs the air curiously, then smiles with a surprised, delighted expression. Static camera, 6 seconds.*

**B – Färsk gurka**
- Seedream: *Vertical 9:16 macro photo, fresh cucumber being sliced on a light wooden cutting board, water droplets, bright soft daylight, clean and fresh, no text.*
- Video: *A knife slowly slices the cucumber, slices fall over, droplets glisten. Slow motion, static camera, 6 seconds.*

**C – Nytvättat**
- Seedream: *Vertical 9:16 photo, hands shaking out a crisp white freshly washed bed sheet in a sunlit Scandinavian bedroom, no text.*
- Video: *The sheet billows in slow motion in the sunlight. 5 seconds.*

**D – För mycket rumsdoft**
- Seedream: *Vertical 9:16 realistic photo, a hand spraying a generic unbranded air freshener can into a living room, a thick visible cloud of mist, no label, no text.*
- Video: *The hand sprays several times, the mist cloud grows heavy, the hand waves it away. 5 seconds.*

**E – Fönstret öppnas**
- Seedream: *Vertical 9:16 photo, a hand opening a white window in a Scandinavian living room, sheer curtains, daylight, no text.*
- Video: *The window swings open and the curtains flutter in the breeze. 5 seconds.*

**F – Som att någon har städat**
- Seedream: *Vertical 9:16 realistic photo, the same woman in her early 60s sitting down on a light grey linen sofa with cushions in a bright Scandinavian living room, smiling, no text.*
- Video: *She runs her hand over the sofa cushion and looks around, impressed. Static camera, 5 seconds.*

**G – HOME sprayas på soffan** (använd `ai-home-hand-sprayar-kudde.jpg` som startbild så att flaskan blir rätt)
- Video: *The hand sprays the cushion twice, a light mist settles, then the hand smooths the fabric. Calm camera, 5 seconds. Do not twist or grip the bottle.*

## Publicering
Se `brand/beskrivningar.md` (hashtags för Home: #soffa #hemmatips).

## Versioner
| Version | Datum | Ändring | Fil |
|---|---|---|---|
| v1 | 2026-10-07 | Som förlagan: fint hem i bild, berättelsen i röst + text. AI-bilder med push-in + Avraz paketvideor. Inga ljudeffekter. 53,9 s | `v1/reset-005-v1.mp4` |
