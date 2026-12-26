# 045 – Detaljen som inte syns (WEAR + MOVE, viral)

**Status:** utkast (v2), 2026-12-26, efter Creative Directors video runda 1. Uppladdad till `UTKAST – dagliga Wear` som `wear-move_detaljen-som-inte-syns.mp4` (Drive 1qc06DoAFb7YZrXauFGC9rFvANEwxLYJY).
**Källa:** Avraz manus `2026-12-25_RESET-WEAR-MOVE_Detaljen-som-inte-syns_v1.pdf` (Drive 1IhSFNAYV0_GWVqZAF_rUoazpZk50WBwz), godkänt. Inga klippförslag i kommentarerna utöver manusets egna klipplänkar.
**Röst:** Magnus (`rnQGZ02KW5bdMteXp4DW`) – enligt manuset. `eleven_v4`, speed 1,2, 2 tagningar, tagning 1 vald (tagning 2 hördes som "kavajern" i `small`). Kontrollerad med stable-ts (`turbo` hela manuset rätt, "spraya" hörs som "spräja"; `small` hörde "sprälla" och "dålig luft" i båda tagningarna). `v1/röst.mp3` = `assets/audio/voiceover/reset-045-v1-magnus-v4.mp3`, Drive `12 Röster` 1eXiSG_94Ua53YrK3aeaZbyMi6_MXTV0N.
**Video:** `v2/reset-045-v2.mp4` (inte i git), 1080×1920, 30 fps, 26,4 s, −15,1 LUFS. Bygg om: `python3 ads/045-detaljen-som-inte-syns/v2/make.py && tools/hyperframes/render.sh ads/045-detaljen-som-inte-syns/v2`. v1 är oförändrad; rösten i v2 är identisk med v1.

## Koncept och mallen (ur manuset)
| Steg | Innehåll |
|---|---|
| Belöning | Igenkänning av en snygg outfit, den osynliga detaljen (lukten) och en produktduo |
| Förväntan | "Vad syns aldrig i en outfitvideo?" – svar vid 2,7 s, sedan "Så fräschar du upp det som redan är rent" |
| Hook | Grundaren i rörelse, kavaj, ansikte och frågan från första bildrutan |
| Delbarhet | "Skicka till någon med bra stil." |
| Förtroende | Verkliga klipp, grundaren och riktiga flaskor, ingen spelad doftreaktion, garanti |
| CTA | "Beställ Reset Wear och Move idag.", resetlabs.se |

## Röstmanus
```
Vad syns aldrig i en outfitvideo? Lukten. Så fräschar du upp det som redan är rent. Reset Wear för kavajen. Reset Move för skorna. Spraya lätt, låt lufttorka. Båda tar bort dålig lukt och fräschar upp. Du som vårdar dina favoriter vet att stil handlar om mer än nya kläder. Skicka till någon med bra stil. Beställ Reset Wear och Move idag.
```
Fonetisk reserv: Ri-sett Wär, Ri-sett Moov.

## Ordlista (riktiga tider) och klipp (v2)
Klippnumren är klippbanken 2026-12-25 (`assets/video/footage/avraz-…-20261225-NNN.mp4`). Nivå 1 = som manuset beskriver.

| Tid (s) | Röst = text i bild | Klipp (sekund i källan) | Nivå |
|---|---|---|---|
| 0,0–2,7 | Vad syns aldrig i en outfitvideo? | 045 0,9: går framåt, ansikte, ingen produkt; beskuret till 0,77 | 1 |
| 2,7–3,5 | Lukten. | 044 2,1: lugnt ansikte | 1 |
| 3,5–4,6 | Så fräschar du upp | 044 0,1: kavajknäppningen med ansiktet kvar (beskuret till 0,75) | 1 |
| 4,6–6,2 | det som redan är rent. | 045 2,5: något närmare | 1 |
| 6,2–7,2 | Reset Wear för | 025 0,8: WEAR-etiketten, bilden något förminskad så att texten hamnar under etiketten | 1 |
| 7,2–8,0 | kavajen. | 052 0,7 | 1 |
| 8,0–9,0 | Reset Move för | 029 1,0: MOVE-etiketten, skorna bakom | 1 |
| 9,0–9,7 | skorna. | 035 3,2 | 1 |
| 9,7–10,6 | Spraya lätt, | 052 0,0 | 1 |
| 10,6–11,5 | (ingen ny röst, texten ligger kvar) | 028 1,2; texten glider upp från samma höjd som förut | 1 |
| 11,5–12,7 | låt lufttorka. | 052 1,0–1,72, något långsammare | 1 |
| 12,7–14,3 | Båda tar bort dålig lukt | 056 1,5 | 1 |
| 14,3–15,3 | och fräschar upp. | 057 2,5 | 1 |
| 15,3–16,9 | Du som vårdar dina favoriter | 035 1,0 | 1 |
| 16,9–18,2 | vet att stil handlar | 006 0,5: han väljer beige kavaj bland plaggen | 1 |
| 18,2–19,9 | om mer än nya kläder. | 039 0,2: han tar av kavajen | 1 |
| 19,9–21,8 | Skicka till någon med bra stil. | 044 0,9 | 1 |
| 21,8–24,2 | Beställ Reset Wear och Move idag. | 057 2,45–4,35, sista rutan hålls | 1 |
| 24,2–26,3 | (slutbild) | 057 fryst vid 3,1: logga "WEAR + MOVE", "Beställ på resetlabs.se", 60 dagars garanti | 1 |

## Avvikelser från manuset (bara bild och tider)
- 035 börjar vid 1,0 (manus 1,8), så att texten överst går fri från huvudet.
- 057 i CTA-delen börjar vid 2,45 (manus 2,0): vid 2,0 fyller ansiktet överkanten där texten står. Källan stoppas vid 4,35, innan flaskorna lutas.
- 052 under "låt lufttorka" stoppas vid 1,72 (manus 1,9): därefter lyfts flaskan mot kavajen igen.
- "Skicka till…" använder 044 0,9 som i manuset; "Lukten" och kavajknäppningen ur samma klipp.
- Slutbildens logga och "WEAR + MOVE" står i en ljus platta, CTA och garanti i en mörk. Ingen enfärgad yta behövdes.
- Sprayavståndet: 052 och 028 används som de står (Avraz, 2026-12-25). Reserven 038/029 används inte som ersättning; 029 finns med i sin egen rad enligt manuset.

## Revision v2 – avbockning av video runda 1
1. ✔ (krav) 16,9–19,9: 006 0,5–1,73 (väljer beige kavaj) och 039 0,2–1,96 (tar av kavajen). Texten går fri från ansiktet.
2. ✔ (krav) Hooken: 045 beskuret till 0,77 av rutan, hela huvudet kvar, inzoomningen behållen, samma sekunder.
3. ✔ (krav) 6,2–7,2: överlägget ligger på y=0, den mörka remsan är borta.
4. ✔ (gärna) 3,5–4,6: beskärning 0,75 i stället för 0,56, ansiktet och knäppningen syns, texten går fri från händerna.
5. ✘ (gärna) Samma höjd går inte: nedtill täcker texten skorna i 028, upptill täcker den ansiktet i 052, och 052 lämnas som den är. Delvis lindrat: vid 10,6 s glider samma textruta upp (0,25 s, samma storlek), så att den inte ser ut som en ny rad.

Lufttorkningen (052, 11,5–12,7 s) är oförändrad – Avraz har inte sagt ja till en ändring.

## Betyg v2 (eget, regler.md §7)
Kärnproblem kvar: ingen ny öppen fråga efter 2,7 s (sitter i det godkända manuset).
- **Belöning 5:** igenkänning av outfiten och en produktduo (6,2–14,3 s), ingen upptäckt utöver det.
- **Förväntan 4:** frågan besvaras vid 2,7 s; därefter inget att vänta på.
- **Hook 6:** större ansikte och kavaj, rörelse mot kameran från första rutan; fortfarande en lugn bild.
- **Delbarhet 4:** "Skicka till någon med bra stil" (19,9 s) ger lite skäl att skicka.
- **Viralitetspotential: 5/10.** Lyftet mot v1 är mellandelen (16,9–19,9 s har ny bild och stor rörelse). Förtroende starkt, CTA tydlig (21,8–26,3 s).
- Förbättringar (kräver nytt manus eller material): fråga 2 direkt efter "Lukten", ett starkare delningsskäl, en sprayning med tydligt avstånd.

## Inläggstext (ur manuset)
En detalj syns aldrig i en outfitvideo: doften. Reset Wear och Reset Move tar bort dålig lukt och fräschar upp. För dina favoriter som redan är rena. Skicka till någon med bra stil. Länk i bion. #resetlabs #klädvård #herrmode #stil

## Betyg (eget, regler.md §7)
Kärnproblem: frågan i hooken besvaras redan vid 2,7 s, och efter det finns ingen ny öppen fråga som håller kvar tittaren.
- **Belöning 5:** nytta och igenkänning av en outfit (6,2–12,7 s), men ingen upptäckt utöver att det finns en produktduo.
- **Förväntan 5:** "Vad syns aldrig" (0–2,7 s) fungerar, "Så fräschar du upp" (3,5–6,2 s) är ett svagt löfte.
- **Hook 6:** rörelse, ansikte och fråga från första rutan; lugn bild utan kontrast eller överraskning.
- **Delbarhet 5:** "Skicka till någon med bra stil" (19,9 s) är en tydlig uppmaning men ett svagt skäl.
- **Viralitetspotential: 5/10.** Förtroende: starkt (riktig person, riktiga flaskor, garanti). CTA: tydlig (21,8–26,3 s).
- Förbättringar: en andra öppen fråga direkt efter "Lukten"; en oväntad bild i hooken; kortare mellandel med kavaj och knäppning (15,3–21,8 s återanvänder samma rörelser); visa spray med tydligt avstånd.

Bättre material vore: en sprayning filmad från sidan så att 20–30 cm syns (052 och 028).

## Creative Director – video runda 1 (2026-12-26)
**Beslut:** revision, till: produktion (`v2/`, levereras utan ny granskning)
**Betyg:** belöning 5 · förväntan 4 · hook 5 · delbarhet 4 → **5/10**

**Det som håller:** texten följer rösten ordagrant (kontrollerad med stable-ts `turbo`), ingen flaska före 6,2 s, −15,1 LUFS, påståendena är rätt, texterna ligger inom säkra ytor och går fria från ansikten, slutbilden har läsbara etiketter och garantirad. Riktig person och riktiga flaskor ger förtroende.

**Varför 5:** frågan besvaras vid 2,7 s och ingen ny öppnas (belöning 6,2–12,7 s är bara "en produkt för kavajen, en för skorna", förväntan dör vid 3,5 s). Hooken är en liten figur långt bort. 16,9–21,8 s är i praktiken samma stillastående bild i 5 s. "Skicka till någon med bra stil" (19,9 s) ger lite skäl att skicka. Fråga 2 och delningsraden sitter i det godkända manuset och rättas inte här. Revisionen gäller det som klippningen kan lyfta.

**Feedback:**
1. **krav** · 16,9–19,9 s – tre nästan likadana helbilder i följd (044, 045, 044), och tagningarna har redan visats (044 1,4–2,7 överlappar "Lukten" 2,1–2,9; 045 1,6–3,3 överlappar 4,6–6,2 s) – inga döda sekunder, ny bild ska vara ny (§4) – byt "vet att stil handlar" (16,9–18,2) till klipp 006 ca 0,5–1,8 (han väljer beige kavaj bland plaggen, Drive 1h3mgK8lcduBqEv5YSakmmLEo8uScz58u) och "om mer än nya kläder" (18,2–19,9) till klipp 039 ca 0,2–1,9 (han tar av kavajen, stor rörelse, Drive 17IfZsc8V4s6zbtAPi6FcTFXF6UdtFh_W). Båda har jag tittat på; välj sekunden så att texten går fri.
2. **krav** · 0,0–2,7 s – han är liten i bild och ansiktet syns knappt i mobilen de första 2 s – hook: starkaste bilden först (§2, §7) – beskär 045 till ca 0,75–0,8 av rutan (ansikte och kavaj stora, hela huvudet kvar) och behåll inzoomningen. Samma klipp och sekunder.
3. **krav** · 6,2–7,2 s – en mörk remsa ca 20 px ligger längst upp (`fit`-läget: flaskbilden börjar på y=20) – syns som ett renderingsfel – lägg överlägget på y=0 eller tona även överkanten.
4. **gärna** · 3,5–4,6 s – huvudet kapas vid ögonen och bilden är uppskalad 1,8 gånger – beskär mindre (ca 0,7) så att ansiktet är med, eller kapa under hakan så att det blir en tydlig närbild på knäppningen.
5. **gärna** · 10,6 s – "Spraya lätt," hoppar från nedtill till överst mitt i samma mening och ser ut som en ny textrad – håll samma höjd om det går utan att täcka skorna eller ansiktet (t.ex. båda överst, med 052 något nedflyttad).

Kravpunkterna kräver inget nytt material, bara två klipp ur Avraz klippbank i Drive.

**Fråga till Avraz (ändras inte utan hans ja):** vid "låt lufttorka" (11,5–12,7 s) sprayar han fortfarande. Samma klipp 052 visar vid ca 3,0–4,2 s hur han hänger upp kavajen, vilket visar lufttorkningen. Han har bett att 052 används som manuset står, så produktionen rör det inte. 052 och 028 i övrigt som beslutat 2026-12-25.
