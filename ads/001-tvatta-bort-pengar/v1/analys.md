# RESET – videoannons v1: analys och förbättringar

**Källa:** `InShot_20261006_145144718.mp4` (Google Drive), 21,1 s, 1080×1920 (9:16), 30 fps, H.264 + AAC.

## Scenlista (nuvarande version)

| Tid | Bild | Kommentar |
|---|---|---|
| 0,0–2,0 | Spargris snurrar i tvättmaskinen | Bra metafor ("du tvättar bort pengar"), men ingen text som förklarar den |
| 2,0–3,0 | Hand lägger handduk i maskinen | Generisk |
| 3,0–4,1 | Elmätare | AI-text syns ("ENERTY") |
| 4,1–5,0 | Vatten forsar in i trumman | |
| 5,0–6,0 | Tvättmedel hälls i facket | AI-text syns ("Siamud") |
| 6,0–7,4 | Hand stryker över noppig stickad tröja | Slitage – tydligt om man förstår poängen |
| 7,4–8,9 | Urtvättad vs mörk t-shirt | Svårt att läsa utan text |
| 8,9–10,0 | Spargrisen igen | |
| 10,0–12,0 | Kvinna luktar på sko, sprayar, ler | **Enda gången produkten används.** Flaskan är liten och i bildkant, ingen synlig spraydimma |
| 12,0–13,4 | Kavaj på galge | Ingen spray |
| 13,4–14,9 | Jeans på stol | Ingen spray |
| 14,9–16,3 | Skor på dörrmatta | Ingen spray |
| 16,3–18,0 | Spargrisen igen (tredje gången) | |
| 18,0–21,1 | Svart bakgrund, liggande (16:9) packshot av MOVE/WEAR/NIGHT, logga, "resetlabs.se / Made in Sweden" | Packshoten fyller ca 1/3 av skärmen. Inget pris, ingen CTA, ingen tagline. Ljudet tystnar |

**Ljud:** −23 LUFS integrerat (lågt för sociala medier; sikta på ca −14 LUFS). Tydliga tysta partier mellan fraserna och 1,9 s tystnad över slutbilden, vilket tyder på att det inte finns någon musikbädd. (Voiceovern är inte transkriberad – lägg in texten här.)

## Det som fungerar

- **Spargrisen i tvättmaskinen** är ett starkt, enkelt och lite roligt visuellt koncept. Behåll det.
- **Problem → lösning** är rätt struktur, och slitage-scenerna (noppig tröja, urtvättad t-shirt) är bra bevis.
- **Kvinnan som luktar på skon och ler** är annonsens mest mänskliga och relaterbara ögonblick.
- Rätt format (9:16) och lagom längd (cirka 20 s).

## Problem, i prioritetsordning

1. **Produkten och varumärket kommer för sent.** RESET syns tydligt först vid 18 s (85 % in). De flesta har scrollat vidare innan dess. Problemdelen tar 10 s.
2. **Ingen text i bild.** De flesta tittar på sociala medier utan ljud. Utan textning förstår man inte varför spargrisen, elmätaren och t-shirtarna visas, eller vad produkten gör.
3. **Lösningen visas nästan inte.** Kavaj, jeans och skor visas utan att någon sprayar på dem. Tittaren ser "kläder", inte "RESET tar bort lukten".
4. **Slutbilden slösar skärmen.** Ett liggande foto i ett stående format ger två tredjedelar svart yta och små flaskor. Det saknas pris/erbjudande, CTA och taglinen "Don't wash. Just reset.". HOME saknas, och det framgår inte att det är ett paket.
5. **Kärnbudskapet sägs aldrig.** "De flesta kläder är inte smutsiga – de luktar bara" är hela idén, men den finns inte i bild.
6. **Spargrisen upprepas tre gånger** utan att utvecklas. Tredje gången kunde den i stället "räddas" (t.ex. tas ut torr, eller maskinen stängs av).
7. **AI-artefakter.** Påhittad text på elmätare, tvättmedel och tröjetikett ("ENERTY", "Siamud") avslöjar AI-material och sänker förtroendet. Beskär eller blurra.
8. **Ljud.** Lågt ljud, ingen musik och tystnad på slutet. Lägg på en musikbädd och normalisera till cirka −14 LUFS.

## Föreslagen ny version (cirka 20 s, gjord för att fungera utan ljud)

| Tid | Bild | Text i bild |
|---|---|---|
| 0–1,5 | Spargrisen snurrar i maskinen (närbild, rörelse direkt) | **"Du tvättar bort pengar."** |
| 1,5–4 | Snabb montage: elmätare → vatten → tvättmedel (ca 0,8 s/bild, AI-text beskuren) | "Vatten. El. Tvättmedel." |
| 4–6 | Noppig tröja → urtvättad t-shirt | "…och plaggen slits ut." |
| 6–7,5 | Kvinnan luktar på skon | **"Men de flesta kläder är inte smutsiga. De luktar bara."** |
| 7,5–9 | Hon sprayar skon, synlig dimma, flaskan i fokus → ler | "MOVE – för skor & träning" |
| 9–10,5 | Spray på kavaj/jeans | "WEAR – för jackor, jeans & stickat" |
| 10,5–12 | Spray över bäddad säng | "NIGHT – känslan av nybäddat" |
| 12–13,5 | Spray på soffa/kuddar | "HOME – för soffa & gardiner" |
| 13,5–15 | Spargrisen tas ut ur maskinen / luckan stängs | **"Don't wash. Just reset."** |
| 15–20 | Stående packshot med alla fyra flaskorna som fyller skärmen | "4-pack 599 kr · resetlabs.se" + knapp/pil "Shoppa nu" |

**Övrigt:**
- Lägg en liten RESET-logga i hörnet från första sekunden.
- Bränn in undertexter för voiceovern.
- Testa två hooks mot varandra: spargrisen (pengar) och kvinnan som luktar på skon (äckel → lättnad).
- Säkra underlag för siffror som "50 liter" innan de används. Undvik hälsopåståenden om sömn och andning (NIGHT) och generella miljöpåståenden.
