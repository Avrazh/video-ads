# 004 – Sluta kemtvätta dina kavajer

| | |
|---|---|
| **Status** | v1 (text i bild + spray-ljud) klar – väntar på röst (v2) |
| **Produkt** | WEAR (kavajer, rockar, kostymer) |
| **Målgrupp** | Män och kvinnor som bär kavaj/rock till jobbet, 25–55 |
| **Plattform & format** | Reels/TikTok 9:16, 23,7 s |
| **Mål** | Viral spridning (kommentarer/debatt) → köp |
| **Material** | Avraz egna mobilklipp (8K, 2026-10-06) – sprayar kavajer och rockar vid klädställningen, se `assets/KATALOG.md` |

## Koncept
Ny vinkel: **kemtvätt** (V14 i `brand/hooks.md`). Kavajer och rockar lämnas på kemtvätt fast de oftast bara luktar. Avraz visar i stället hur han sprayar sina kavajer med WEAR. Provocerande hook ("Sluta kemtvätta…") som väcker debatt, och en ärlig nyans på slutet ("Spara kemtvätten till fläckarna.") som gör budskapet trovärdigt.

## Varför den kan spridas
- **Provocerande påstående** i första bildrutan → folk stannar och kommenterar ("men fläckar då?!").
- **Sniff-testet** i första bilden – alla har luktat på en kavaj för att se om den "klarar en dag till".
- **Den menande blicken** in i kameran på "…de luktar bara." – igenkänning och humor.
- **Äkta person, äkta garderob** – grundaren själv, inte en reklamfilm.
- **Svaret på invändningen** kommer i slutet ("Spara kemtvätten till fläckarna") → trovärdigt.
- **Loopar:** han går ut ur bild med kavajen över axeln → slutbild → tillbaka till sniff-testet.

## Klippschema v1 (text i bild)
Texten ligger på 60 % av höjden – under händer och flaska, ansiktet är fritt. Ingen vattenstämpel (skulle hamna på ansiktet).

| Tid | Bild (källa) | Text |
|---|---|---|
| 0,0–2,0 | Luktar på brun rock, inzoomat (174228 25,5 s) | Sluta kemtvätta dina kavajer. |
| 2,0–3,8 | Håller fram WEAR mot kameran, inzoomat (174228 10,9 s) | Gör så här i stället. |
| 3,8–5,8 | Luktar på beige kavaj, fodret syns (174832 31,2 s) | De flesta kavajer är inte smutsiga… |
| 5,8–7,0 | Menande blick in i kameran (174832 14,3 s) | …de luktar bara. |
| 7,0–8,6 | Sprayar grå kavaj (174429 22,1 s) | Spraya… |
| 8,6–10,4 | Sprayar brun rock på galgen (174429 47,3 s) | …och låt den torka. |
| 10,4–12,0 | Sprayar mörkblå kavaj – synlig dimma (174642 10,4 s) | Tar bort dålig lukt… |
| 12,0–13,7 | Sprayar beige kavaj (174832 34,0 s) | …och fräschar upp. |
| 13,7–16,1 | Montage, 0,8 s per bild: grå kavaj, brun rock, mörkblå kavaj | Kavajen. · Rocken. · Kostymen. |
| 16,1–18,1 | Ler mot flaskan (174429 59,0 s) | Ingen kemtvätt. Ingen väntan. |
| 18,1–20,2 | Kavajen över axeln, ler mot kameran (174832 46,2 s) | Spara kemtvätten till fläckarna. |
| 20,2–23,7 | Slutbild WEAR (AI-bild, flaska på beige kavaj) | Tar bort dålig lukt och fräschar upp. · Shoppa på resetlabs.se |

Ljud v1: bara spray-ljud (`spray.wav`) där sprayningarna hörs svagt i originalljudet. Tas bort när rösten läggs på.

## Röst (ElevenLabs) – klistra in hela texten på en gång
Samma röst som 001/003 (Elin): hastighet 1,0–1,05, stabilitet 40–45, likhet 75, stil 0–15.
**Bäst: Avraz läser in texten själv** (mobilen räcker, tyst rum, 20–30 cm från munnen) – grundarens egen röst gör videon ännu mer äkta. Kör den gärna genom ElevenLabs Voice Changer, eller skicka den rå så rensar jag ljudet.
```
Sluta kemtvätta dina kavajer.
Gör så här i stället.
De flesta kavajer är inte smutsiga – de luktar bara.
Spraya… och låt den torka.
Reset Wear tar bort dålig lukt – och fräschar upp.
Kavajen, rocken, kostymen…
Ingen kemtvätt. Ingen väntan.
Spara kemtvätten till fläckarna.
```
Om "Reset Wear" får svenskt uttal: generera om raden som `Ri-sett Wär tar bort dålig lukt – och fräschar upp.`

## Hook-varianter att testa (byt bara första texten/repliken)
- "Din kavaj behöver ingen kemtvätt."
- "Kemtvätt? För en kavaj som bara luktar?"

## Publicering
- **Caption:** "Hur ofta kemtvättar du kavajen? 👇 (Fläckar räknas inte 😉) #kavaj #herrmode #stil #lifehack #reset"
- **Pinna kommentar:** "Funkar på rocken och kostymen också."
- v1 utan röst: lägg gärna på ett trendande ljud i appen (låg volym) – spray-ljuden finns kvar under.

## Ljudet i originalklippen
Klippen har inget användbart tal – bara rumsbrus (ca −50 LUFS) där sprayningarna hörs svagt. Rösten läggs därför på separat.

## Versioner
| Version | Datum | Ändring | Fil |
|---|---|---|---|
| v1 | 2026-10-07 | Text i bild + spray-ljud, ingen röst, 23,7 s | `v1/reset-004-v1.mp4` |
