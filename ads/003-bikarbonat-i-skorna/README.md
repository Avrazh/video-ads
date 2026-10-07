# 003 – Bikarbonat i skorna

| | |
|---|---|
| **Status** | v5 klar (9:16 + 4:5, bara Elins röst, inga effekter) – redo att publicera |
| **Produkt** | MOVE |
| **Målgrupp** | Alla med luktande skor – tränande, föräldrar, pendlare |
| **Plattform & format** | 4:5 för Meta-flödet (annonser) · 9:16 för Reels/TikTok (organisk spridning) · 14,7 s |
| **Mål** | Viral spridning (kommentarer, delningar) → köp |

## Koncept
"Huskur-myten": luktande skor → tipset alla ger är bikarbonat. Vi visar hur det dammar och ställer frågan *"…och lukten?"* – utan att påstå något om bikarbonat – och visar sedan det enklare sättet: MOVE tar bort dålig lukt.

## Varför den kan spridas
- **Hook alla förstår:** "Luktar dina skor?" – direkt igenkänning, och nästa bild förklarar *varför* bikarbonat (tipset alla ger).
- **Öppen fråga** ("…och lukten?") → folk kommenterar "funkar visst!" / "funkar inte alls" → diskussion = mer spridning.
- **Visuell kontrast:** damm och smuts → ren sko.

## Manus v2
| Tid | Bild | Text i bild |
|---|---|---|
| 0,0–1,2 | Bikarbonatpaketet över skon | Luktar dina skor? |
| 1,2–3,0 | Pulvret börjar rinna | Tipset alla ger: bikarbonat. |
| 3,0–4,8 | Pulvret yr | Men det dammar överallt… |
| 4,8–6,8 | Dammoln över skon | …och lukten? |
| 6,8–7,8 | MOVE sprayas i skon | Det finns ett enklare sätt. |
| 7,8–10,4 | Lukten lyfter ur fibrerna | Tar bort dålig lukt. |
| 10,4–11,7 | Ren sko | Inget damm. Bara fräscha skor. |
| 11,7–14,7 | Slutbild MOVE | Tar bort dålig lukt. · Shoppa på resetlabs.se |

## Voiceover (ElevenLabs) – klistra in
Röst: Sanna (Calm and Soothing) eller en lite piggare röst. Hastighet 1.0. Två tagningar med samma röst:

**1. Svensk tagning** (pausen på 1,2 s är där produktnamnet klipps in):
```
Luktar dina skor? <break time="0.3s" />
Tipset alla ger: bikarbonat. <break time="0.4s" />
Men det dammar överallt… <break time="0.5s" />
och lukten? <break time="0.8s" />
Det finns ett enklare sätt. <break time="1.2s" />
Tar bort dålig lukt. <break time="0.5s" />
Inget damm. Bara fräscha skor.
```
**2. Engelsk tagning** (separat generering, ger engelskt uttal):
```
Reset Move.
```
När båda filerna finns klipper Claude in "Reset Move." i pausen och tajmar om klippen efter rösten.

## Ny röst (v4) – manus
Samma röst som annons 001 (ElevenLabs Elin – Neutral and Clear) så att RESET får en igenkännbar röst. Klistra in hela texten på en gång:
```
Luktar dina skor? Alla säger samma sak: häll i bikarbonat.
Men det finns ett enklare sätt.
Reset Move tar bort dålig lukt – och fräschar upp.
Inget damm. Bara fräscha skor.
```
Om "Reset Move" får svenskt uttal: generera om raden som `Ri-sett Moov tar bort dålig lukt – och fräschar upp.`
Hook-variant att A/B-testa (byt bara rad 1): `Du vet de där skorna som ingen vill sitta bredvid? Alla säger: häll i bikarbonat.`

v4 blir kortare (ca 12–13 s): raden om dammet och "…och lukten?" stryks (Avraz beslut) – bikarbonatdelen kortas, texten i bild följer rösten, slutbilden får "Tar bort dålig lukt och fräschar upp." (4:5 + 9:16).

## v3 – tajmning mot rösten
Röst: `assets/audio/voiceover/reset-003-sv-adam.mp3` (pausen 9,8–11,5 s kortad till 0,5 s i bygget).

| Tid | Bild | Text | Röst |
|---|---|---|---|
| 0,0–1,4 | Paketet över skon | Luktar dina skor? | Luktar dina skor? |
| 1,4–4,3 | Pulvret börjar rinna | Tipset alla ger: bikarbonat. | Tipset alla ger: bikarbonat. |
| 4,3–6,3 | Pulvret yr | Men det dammar överallt… | Men det dammar överallt… |
| 6,3–7,7 | Dammoln | …och lukten? | och lukten? |
| 7,7–9,0 | Hand sprayar MOVE på sneakers (bild) | Det finns ett enklare sätt. | Det finns ett enklare sätt. |
| 9,0–10,1 | MOVE sprayas i skon | Det finns ett enklare sätt. | *(här klipps "Reset Move." in)* |
| 10,1–12,8 | Lukten lyfter ur fibrerna | Tar bort dålig lukt. | Tar bort dålig lukt. |
| 12,8–15,2 | Ren sko | Inget damm. Bara fräscha skor. | Inget damm. Bara fräscha skor. |
| 15,2–18,2 | Slutbild MOVE | Tar bort dålig lukt. · Shoppa på resetlabs.se | – |

## Största förbättringen kvar: en ansiktsreaktion som hook
Ett ansikte som rynkar på näsan stoppar scrollandet bättre än ett paket bikarbonat. Generera i OpenArt (9:16, minst 720p):
- **Seedream (startbild):** *Vertical 9:16 realistic smartphone photo, Scandinavian hallway, a young man sitting on a wooden bench holding a worn white running sneaker close to his nose, face scrunched in disgust, natural evening light, no text, no logos.*
- **Video (rörelse):** *He sniffs the sneaker, recoils with an exaggerated disgusted face and holds the shoe at arm's length. Static camera, 4–5 seconds.*

Den blir första scenen med texten "Luktar dina skor?".

## Publicering
- **9:16 på TikTok/Reels** med ett trendande ljud lågt under → störst chans att spridas.
- **4:5 som betald annons** i Meta-flödet (musik från Metas Sound Collection, inte trendande låtar).
- **TikTok-beskrivning (rekommenderad)** – fråga som lockar kommentarer, sökord ("luktande skor") och svenska hashtags så att TikTok visar den för svenska tittare:
  ```
  Bikarbonat i skorna – funkar det på riktigt? 🤔👟
  Skriv din bästa huskur mot luktande skor 👇

  Reset Move tar bort dålig lukt och fräschar upp – utan damm.

  #luktandeskor #skolukt #bikarbonat #huskur #svensktiktok
  ```
- **Alternativ (humor, får folk att tagga):** "POV: du ska ta av dig skorna hemma hos svärföräldrarna 😬👟 Tagga någon som behöver se det här. #luktandeskor #skolukt #lifehack #svensktiktok"
- **Pinna kommentar:** "Funkar på gymväskan och träningskläderna också 🎒"
- **Svara på kommentarerna** de första timmarna – det håller igång diskussionen.

## Källmaterial
- Bikarbonatklippet är utklippt ur `assets/video/ads/reset-000-bikarbonat-i-skorna.mp4` (bildytan 1080×608, utan den gamla inbrända texten) och visas på suddig bakgrund (`fit: blur`).

## Versioner
| Version | Datum | Ändring | Fil |
|---|---|---|---|
| v1 | 2026-10-07 | 4:5, text + ljudeffekter | `v1/reset-003-v1-4x5.mp4` |
| v2 | 2026-10-07 | Förklarande början, "Tar bort dålig lukt.", ingen engelsk tagline. 4:5 och 9:16 | `v2/reset-003-v2-4x5.mp4`, `v2/reset-003-v2-9x16.mp4` |
| v5 | 2026-10-07 | Som v4 men utan ljudeffekter – bara rösten | `v5/reset-003-v5-9x16.mp4`, `v5/reset-003-v5-4x5.mp4` |
| v4 | 2026-10-07 | Ny röst (Elin, samma som 001), raden om dammet struken, "Reset Move tar bort dålig lukt – och fräschar upp.", MOVE-bild på "…och fräschar upp", slutbild "Tar bort dålig lukt och fräschar upp." (15,8 s) | `v4/reset-003-v4-9x16.mp4`, `v4/reset-003-v4-4x5.mp4` |
| v3 | 2026-10-07 | Svensk voiceover (ElevenLabs Adam), bilderna tajmade efter rösten, pausen för produktnamnet kortad, sprayscen med MOVE inlagd (18,2 s) | `v3/reset-003-v3-4x5.mp4`, `v3/reset-003-v3-9x16.mp4` |
