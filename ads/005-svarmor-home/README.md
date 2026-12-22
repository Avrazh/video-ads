# 005 – Svärmor: "Vad är det som doftar här?"

| | |
|---|---|
| **Status** | v3 klar (som v2, Avraz syns inte i bild) – S11 och S15 är fortfarande bilder |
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

## Storyboard – sekvens för sekvens
![storyboard](storyboard.jpg)

Rösten (`reset-005-elin-snabbare.mp3`, 51 s) är färdig – bilderna läggs efter den. **Mål: rörliga klipp överallt** (förlagan har inga stillbilder).
**Döp filerna efter sekvensen** när du laddar upp i Drive `Annons material/00 Inkorg`, t.ex. `005-S04.mp4` (fler varianter: `005-S04b.mp4`) – då vet jag var de ska in.

| # | Tid (s) | Röst | Bild | Status |
|---|---|---|---|---|
| S01 | 0,0–2,8 | Min svärmor kom på besök och hon sa… | Dörren öppnas, kameran glider in – `ai-home-dorr-oppnas-in-i-hemmet.mp4` 0,0–2,8 s (HOOK) | ✅ finns |
| S02 | 2,8–4,8 | Vad är det för doft jag känner? | Soffan i solljuset, gardinen fladdrar – samma klipp 3,6–5,6 s | ✅ finns |
| S03 | 4,8–6,5 | Det doftar friskt… | Gurkan på skärbrädan – `ai-home-gurka-skars.mp4` 0,0–1,6 s | ✅ finns |
| S04 | 6,5–9,0 | lite som färsk gurka… | Första snittet – samma klipp 1,6–3,7 s. ⚠️ Använd inte 3,8–5,0 s (en gurkbit försvinner ur bild) | ✅ finns |
| S05 | 9,0–11,1 | lite som nytvättat. | Kvinna sprayar täcket – `ai-night-sprayar-sangen.mp4` 0,0–2,1 s | ✅ finns (360p – byt gärna mot skarpare) |
| S06 | 11,1–13,7 | Inte sött, inte tungt… | Hand stryker över kudden – `ai-home-hand-pa-kudde.mp4` 0,0–2,6 s | ✅ finns |
| S07 | 13,7–17,8 | …starka parfymdoften… sprayat för mycket… | Kvinna sprayar för mycket, hostar – `ai-home-for-mycket-rumsdoft.mp4` 0,0–4,1 s | ✅ finns |
| S08 | 17,8–20,7 | …fönstret öppet resten av dagen. | Hon viftar bort dimman vid fönstret – samma klipp 3,5–6,0 s (fönstret öppnas inte i klippet) | ✅ finns |
| S09 | 20,7–25,0 | En doft som stannar en stund… försvinner lugnt. | Kudden i solljuset (samma klipp 3,6–5,0 s, lite slowmotion) → soffan och gardinen (`ai-home-dorr-oppnas-in-i-hemmet.mp4` 3,9–5,9 s) | ✅ finns |
| S10 | 25,0–26,7 | Som att någon har städat. | Hon slätar till täcket – `ai-night-sprayar-sangen.mp4` 4,4–5,6 s | ✅ finns (360p) |
| S11 | 26,7–30,7 | Men du behöver inte gissa… Det är Reset Home. | HOME-flaskan, kameran åker in | 🎬 generera (startbild finns) |
| S12 | 30,7–32,7 | Ett svenskt familjeföretag. | Paketet i hallen (`avraz-home-dorr-paket-pa-golvet.mp4` 3,6–5,6 s) – Avraz syns inte (kvinnoröst) | ✅ finns |
| S13 | 32,7–35,7 | Du sprayar på soffan, kuddarna och gardinerna… | Plan B: `ai-home-hand-sprayar-kudde.jpg` med inzoomning | ✅ (bild) |
| S14 | 35,7–38,8 | …tar bort dålig lukt och fräschar upp. | Plan B: kuddklippet spegelvänt och inzoomat (hunden struken) | ✅ |
| S15 | 38,8–41,1 | Doften heter Fresh Cucumber. | HOME-flaskan bredvid gurkskivor | 🎬 generera |
| S16 | 41,1–45,7 | Kläderna, sängen och skorna – Wear, Night, Move. | WEAR-, NIGHT-, MOVE-bilder | ✅ finns |
| S17 | 45,7–49,1 | Prova Reset Home… doftar den inte som jag beskrev… | Dörren öppnas – paketet på hallgolvet | ✅ finns |
| S18 | 49,1–51,0 | …får du pengarna tillbaka. | Tillbaka i hemmet (S01-klippet 3,0–4,9 s) – loopar mot början | ✅ finns |

## OpenArt-prompter (9:16, minst 720p, 5–8 s, ingen text, lugn kamera)

**Realism – lägg till i ALLA prompter** (gör att det ser filmat ut, inte AI/reklam):
- Seedream: *Shot on iPhone 15 Pro, candid real-life photo, natural daylight only, true-to-life colors, slight imperfections (a crumb, a crease in the fabric, a fingerprint), real home not a showroom, realistic skin texture with pores, subtle film grain, no CGI, no 3D render, no glossy advertising look, no oversaturation.*
- Video: *Handheld smartphone footage with slight natural hand movement, real-time speed unless stated, realistic physics, natural motion blur, no morphing, no warping, no extra fingers, objects keep their shape.*
- Undvik orden: *perfect, flawless, cinematic, ultra-detailed, 8K, hyperrealistic, glossy* – de ger AI-looken.

**S03+S04 (en video, `005-S03-S04.mp4`)**
- Seedream: *Vertical 9:16 photo, shot on iPhone 15 Pro, an ordinary Scandinavian home kitchen counter in morning daylight, a fresh green cucumber with a few water drops on a used light wooden cutting board, a kitchen knife beside it, a few cucumber slices already cut, a tea towel and a glass of water in the background slightly out of focus, a woman's hand with natural skin resting near the board, candid real-life photo, true-to-life colors, subtle film grain, no CGI, no glossy advertising look, no text, no logos.*
- Video: *Handheld smartphone footage. The hand picks up the knife and slices the cucumber in a few normal, real-time cuts, slices tip over naturally, a little juice on the board, a water drop runs down the cucumber skin. Slight natural hand movement of the camera, realistic physics, no morphing, the knife and fingers keep their shape. 6 seconds.*
Stil för alla: *bright Scandinavian home, soft natural daylight, light linen and wood tones, clean and calm, realistic, no text, no logos.* Lägg till den i varje Seedream-prompt så att klippen hänger ihop.

| # | Seedream (startbild) | Video (rörelse) |
|---|---|---|
| S01 | Vertical 9:16 photo, spotless bright Scandinavian kitchen and living room, white cabinets, wooden table, plants, morning sun | Slow smooth dolly forward into the room, 6 s |
| S02 | Vertical 9:16 photo, bright hallway with sheer white curtains by a window, sunlight | Curtains sway gently, light shifts, 5 s |
| S03 | Vertical 9:16 macro photo, water droplets on fresh green leaves, backlit by sun | Droplets glisten and slowly roll off a leaf, 5 s |
| S04 | Vertical 9:16 macro photo, fresh cucumber on a light wooden board, water droplets | A knife slowly slices the cucumber, slices fall over, slow motion, 6 s |
| S05 | Vertical 9:16 photo, hands holding a crisp white freshly washed sheet in a sunlit bedroom | The sheet is shaken out and billows in slow motion, 5 s |
| S06 | Vertical 9:16 close-up, hand resting on a soft beige linen cushion on a sofa | The hand slowly strokes over the cushion, 5 s |
| S07 | Vertical 9:16 photo, hand holding a generic unbranded aerosol air freshener in a living room, no label | The hand sprays several times, a thick heavy cloud of mist fills the air, the hand waves it away, 5 s |
| S08 | Vertical 9:16 photo, hand on the handle of a white window, sheer curtains | The window swings open, curtains flutter in the breeze, 5 s |
| S09 | Vertical 9:16 photo, light grey linen sofa with cushions, sunlight through sheer curtains | Sunbeams slowly move across the sofa, dust sparkles in the light, very calm, 6 s |
| S10 | Vertical 9:16 close-up, hand on a folded knit throw on a tidy sofa | The hand smooths and straightens the throw, 5 s |
| S11 | Startbild: `assets/images/lifestyle/ai-home-sten-svensk-flagga.jpg` | Slow push-in towards the bottle, light reflections move over it, bottle stays still, 5 s |
| S13 | Startbild: `assets/images/lifestyle/ai-home-hand-sprayar-kudde.jpg` | The hand sprays the cushion twice, light mist settles, the hand smooths the fabric. Do not twist or grip the bottle, 5 s |
| S14 | Startbild: `assets/images/lifestyle/ai-home-hund-i-soffan.jpg` | The dog lifts its head, sniffs the air and wags calmly, 5 s |
| S15 | Vertical 9:16 photo, RESET HOME bottle (use product image as reference) on a light marble counter next to fresh cucumber slices with droplets | Slow orbit around the bottle, droplets glisten, 5 s |

**Prioritet:** S01 (hooken) → S04, S07, S08 (de mest visuella) → resten. Allt som saknas fylls tills vidare med stillbilderna från v1.

## Publicering
Se `brand/beskrivningar.md` (hashtags för Home: #soffa #hemmatips).

## Versioner
| Version | Datum | Ändring | Fil |
|---|---|---|---|
| v1 | 2026-10-07 | Som förlagan: fint hem i bild, berättelsen i röst + text. AI-bilder med push-in + Avraz paketvideor. Inga ljudeffekter. 53,9 s | `v1/reset-005-v1.mp4` |
| v2 | 2026-10-07 | Rörliga AI-klipp S01–S10 (dörren, gurkan, sängen, kudden, rumsdoften). S13–S14 plan B: HOME-bilden + kuddklippet (OpenArt-klippet `005-S13-S14` hade fel flaska och glitch – används inte). S11 och S15 bilder. 53,9 s | `v2/reset-005-v2.mp4` |
| v3 | 2026-10-07 | Som v2 men Avraz syns inte (kvinnoröst + man i bild krockade, Avraz beslut): S12 = paketet i hallen, "Det är Reset Home" = HOME-närbild med svenska flaggan, slutet tillbaka i hemmet (loopar). 53,9 s | `v3/reset-005-v3.mp4` |
