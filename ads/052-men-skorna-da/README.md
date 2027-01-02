# 052 – Men skorna då? (MOVE, viral)

**Produkt:** Reset Move
**Status:** utkast (v3) i `1 Utkast` 2027-01-02 (nytt uttal av "Reset Move" efter önskemål i appen). v2 ligger kvar i Utkast. Beställt i appen RESET Videoflöde: "en video annons med olika klipp som går snabbt för Move, rösten ska vara en tjejröst och följa våra regler".
**Målgrupp:** den som tränar (gymmaren och löparen), kvinnor och män.
**Typ:** viral.
**Vinkel:** det man inte tvättar. Tröjan åker i maskinen efter varje pass, skorna och gymväskan gör det inte.
**Format:** 9:16, snabbklippt (ca 20 klipp, de flesta 0,7–1,5 s), kvinnlig berättarröst.

## Mallen

| Steg | Innehåll |
|---|---|
| 1. Belöning | Igenkänning (väskan som dras igen så att lukten stannar), nytta (spraya skorna och väskan, låt torka) och lite humor. Reset Move är det som löser båda. |
| 2. Förväntan | "Men skorna då?" Direkt efter svaret (de får stå kvar i hallen) kommer nästa fråga: "Och gymväskan?" Vid ca 9 s lovas lösningen ("utan tvättmaskin"), och vid ca 11 s visas den. |
| 3. Hook (0–3 s) | Svettig man grimaserar åt sin träningssko från första bildrutan, klipp till tvätten in i maskinen, sedan skorna. |
| 4. Delbarhet | "Skicka till den vars gymväska du inte vågar öppna." |
| 5. Förtroende | Demo på skor och väska, 60 dagars pengarna-tillbaka-garanti på slutbilden. |
| 6. CTA | "Beställ Reset Move idag." · resetlabs.se |

- **Inre mening:** "Den där väskan vill jag inte öppna."
- **Efteråt:** att ta av dig skorna var som helst utan att tänka på det.

## Varför just detta
- Önskemålet kräver många olika klipp i högt tempo. Berättelsen är en rad korta bilder (tröja, maskin, skor, hall, väska, spray, fötter) och kan bäras av olika klipp.
- Hooken ställer två vanor mot varandra, något tittaren själv gör. Lärdomen är att en hook som säger något om tittarens vana håller kvar längst (031, 018). Den byggde på mormorvinkeln, så stödet här är svagt.
- Inte gjort: skor mot träningströja med tvättmaskinen som öppning finns inte i registret för Move.
- Bortvalda förslag:
  - "Tre saker du tar till gymmet men aldrig till tvättmaskinen" (kepsen, väskan, skorna). Starkare lista, men vårt enda kepsklipp går inte att hämta från Drive.
  - "Dina skor har aldrig duschat." Bra skämt, men vi har inget duschklipp.

## Röstmanus

**Röst:** Elin (`4Ct5uMEndw4cJ7q0Jx0l`) – ung kvinna, neutral och tydlig, låter inte som reklam. Inte använd i de två senaste annonserna med röst (051 Evelina, 046 Evelina).

```
Tröjan tvättar du direkt. Men skorna då? De får stå kvar i hallen. Och gymväskan? Den drar du bara igen, och lukten får stanna. Båda går att fräscha upp utan tvättmaskin. Spraya, och låt torka. Reset Move tar bort dålig lukt, och fräschar upp. Sen kan du ta av dig skorna var som helst, utan en tanke. Skicka till den vars gymväska du inte vågar öppna. Beställ Reset Move idag.
```

Fonetisk reserv: `Ri-sett Moov`.

**Längd:** 70 ord. v1: 26,1 s (Elin, `eleven_v4`, speed 1,2, tagning 2, bara kortare pauser). Rösten: `v1/röst.mp3`, i Drive `12 Röster` 1Lm_4HZMdaFNLe97Q4RZHAWeafKpna1BG. Kontrollerad med stable-ts (turbo): hela manuset rätt.

## Ordlista (v1, riktiga tider)

Texten i bild är ordagrant som rösten. Ingen RESET-flaska i bild före 11,3 s (i skåpklippet håller handen en orange sak som inte är vår). Nivå enligt `regler.md` §4.

| Tid (s) | Röst = text i bild | Klipp (sekund i källan) | Nivå |
|---|---|---|---|
| 0–1,0 | Tröjan tvättar du direkt. | `ai-move-man-luktar-pa-sko-1080.mp4` från 1,15, grimas, flaskan utanför utsnittet | 1 |
| 1,0–1,8 | (samma text) | `stock-tvatt-hand-lagger-mork-tvatt-i-maskinen.mp4` från 0,8 | 2 (mörk tvätt, ingen tröja tydligt) |
| 1,8–3,1 | Men skorna då? | `ai-move-kvinna-sprayar-sko-kavaj-jeans.mp4` 5,6– (skor på dörrmattan) | 1 |
| 3,1–4,7 | De får stå kvar i hallen. | `avraz-move-sprayar-skor-i-hallen.mp4` 0,1– (innan handen kommer in) | 1 |
| 4,7–6,1 | Och gymväskan? / Den drar du | `ai-move-sprayar-gymvaska-och-skor-omkladningsrum.mp4` 4,5–, 0,8×, flaskan bortskuren | 1 |
| 6,1–7,0 | bara igen, | `stock-move-oppnar-gymskap.mp4` 3,95–4,9 baklänges (skåpet stängs) | 3 |
| 7,0–8,6 | och lukten får stanna. | `stock-move-fotter-i-sneakers-pa-banken.mp4`, inzoomat på skorna | 3 |
| 8,6–9,9 | Båda går att fräscha upp | `stock-move-knyter-loparsko-pa-banan.mp4` | 2 (bara skor, ingen väska) |
| 9,9–11,3 | utan tvättmaskin. | `ai-move-kvinna-…` 7,6– (tom tvättmaskin) | 1 |
| 11,3–12,0 | Spraya, | `avraz-move-spray-svarta-skor-narbild-20261225-028.mp4` 1,2– | 1 |
| 12,0–13,0 | och låt torka. | gymväskeklippet 1,0–, närmare utsnitt | 1 |
| 13,0–13,7 | Reset Move | `avraz-move-flaska-och-skor-nara-kamera-20261225-029.mp4` 0,8– | 1 |
| 13,7–15,2 | tar bort dålig lukt, | hallklippet 13,0– (gröna skor sprayas) | 1 |
| 15,2–16,2 | och fräschar upp. | `avraz-move-grundaren-luktar-pa-skor-20261225-032.mp4` 0,35– | 1 |
| 16,2–17,6 | Sen kan du ta av dig skorna | `stock-tar-av-vita-sneakers.mp4` | 1 |
| 17,6–20,0 | var som helst, utan en tanke. | `avraz-strumpfot-pa-taget-loafers.mp4` | 2 |
| 20,0–21,5 | Skicka till den vars gymväska | `ai-move-vaska-under-skrivbord.jpg`, långsam inzoomning | 2 (väska på kontor) |
| 21,5–23,0 | du inte vågar öppna. | mannen i hooken 2,0–, tätare utsnitt | 3 |
| 23,0–26,1 | Beställ Reset Move idag. | Slutbild: logga, packshot (`ai-move-rosa-staende.jpg`), "Tar bort dålig lukt och fräschar upp.", "Spara upp till 45 % med paket", "Beställ på resetlabs.se", garantin | 1 |

**Till produktionen:** titta på kontaktark före bygget, ingen flaska före 11,1 s och grimasen ska synas tydligt i mobilen. Mannen i hooken är ett uppskalat AI-klipp (360×640 i grunden) och blir mjukt med utsnittet; skärp lätt. Använd inte montagets första 4 sekunder före 11,1 s (kvinnan håller flaskan) eller `trybe-okand-svarta-skor-utdrag.mp4` där (flaskor i bakgrunden). De vita flatlay-klippen `20261227_…` går inte att hämta. Videon AI-märks.

## v1 – bygget

Bygg: `python3 ads/052-men-skorna-da/v1/make.py && tools/hyperframes/render.sh ads/052-men-skorna-da/v1`. Ljud −15 LUFS. Videon AI-märks.

**Avvikelser från manusets bildförslag**
- Hallen: `avraz-move-sprayar-skor-i-hallen.mp4` i stället för `Flera-par-…-143712.mp4` (samma inspelning, fanns redan i repot; används två gånger, som manuset tillät).
- "Reset Move": den filmade flaskan (029, aldrig publicerad) i stället för `ai-move-narbild.jpg`, som använts i många annonser.
- "Tröjan tvättar du direkt." står som en textrad över två bilder.
- Slutbildens rubrik är röstens "Beställ Reset Move idag." i stället för "Reset Move".
- AI-montaget hade "RESET WEAR" tryckt i skornas innersulor (fel produkt och före lösningen). Texten är borttagen med inpainting i det importerade klippet.

**Bättre material vore:** en filmad gymväska som dras igen och öppnas med en reaktion, samma skopar genom hela videon, och en tröja som tydligt går in i maskinen.

**Avraz klipp som använts ofta:** inget. Hallklippet har gått ut i två videor (033, 046), mannen och skåpet/fötterna i en (033).

**CD:s kravpunkter (manus runda 1) i videon:** ✔ grimas från första bildrutan · ✔ löftet "Båda går att fräscha upp utan tvättmaskin" vid ca 8,6 s · ✔ kortare mitt med lukten nämnd · ✔ produktdelen kort · ✔ högst två användningar per källklipp, med olika utsnitt.

## Betyg på v1 (produktionens egen bedömning, `regler.md` §7)
| Pelare | Betyg | Varför |
|---|---|---|
| Belöning | 6 | Igenkänning 0–8 s och en enkel lösning vid 11–15 s, ingen riktig överraskning. |
| Förväntan | 6 | "Men skorna då?" (1,8 s) och löftet (8,6 s) håller; efter 15 s finns ingen ny fråga. |
| Hook | 7 | Grimas och text från första bildrutan; mannen är ett mjukt uppskalat AI-klipp. |
| Delbarhet | 6 | Delningsraden pekar ut en person, men kommer först vid 20 s. |

**Viralitetspotential: 6/10.** Viktigast att förbättra: äkta klipp på väskan som öppnas, samma skor genom videon, kortare del efter 15 s. Förtroende: demo och garanti. CTA: slutbild, 3,1 s.

## Manusregler
Används: fråga tidigt (1), nästa tanke (8), levande verb (9), skicka med skäl (10), ny anledning var 5–10 s (11), fråga 2 direkt (12), efteråt (13). Saknas: uttalat löfte inom 5 s (3), tal (5), numrering (7) och förtroende i rösten (6), för att hålla tempot.

## Inläggstext

```
Tröjan åker i tvätten efter varje pass. Men skorna då? 👟
Reset Move tar bort dålig lukt och fräschar upp. Spraya, låt torka, klart.

Vad är värst hemma hos dig, skorna eller gymväskan? 👇
Länk i bion 👆

#resetlabs #gym #träning #luktandeskor #svensktiktok
```

## Förslag till banken
- **Används:** problem "Skorna luktar" och "Gymväskan från i går", delningsraden i ny form av "Skicka till den vars skor …" (017).
- **Nytt problem:** "Träningskläderna tvättas efter varje pass, skorna och väskan aldrig."
- **Ny hook:** "Tröjan tvättar du direkt. Men skorna då?"
- **Nytt avslut:** "Skicka till den vars gymväska du inte vågar öppna."

## Ändrat i revision 1
1. Öppnar på en grimas från första bildrutan. Kvinnan i montaget ler och håller flaskan, så mannen i `ai-move-man-luktar-pa-sko-1080.mp4` används i stället. Ny första mening: "Tröjan tvättar du direkt.", "Men skorna då?" börjar vid ca 1,4 s.
2. Löfte tillagt efter gymväskan: "Båda går att fräscha upp utan tvättmaskin." (ca 9 s).
3. Mitten kortad och lukten nämnd: "De får stå kvar i hallen." och "Den drar du bara igen, och lukten får stanna." 70 ord.
4. Produktdelen kortad till "Spraya, och låt torka.". Efteråt-bilden är kvar.
5. Högst två användningar per källklipp, med olika utsnitt. Carolinas klipp struket. Svarta skor-klippet används inte, det har flaskor i bakgrunden.

## Creative Director – manus runda 1 (2027-01-02)
**Beslut:** revision, till: manusforfattare
**Betyg:** belöning 6 · förväntan 5 · hook 6 · delbarhet 6 → 6/10 (gränsen är 7)
Inga brott mot förbuden. Rösten (Elin) och vinkeln håller. En revision: bocka av kravpunkterna, sedan kan manuset byggas. Videon granskas som vanligt.

**Feedback:**
1. **krav** – 0–3 s – Starkaste bilden (kvinnan som luktar på skon och grimaserar) kommer först vid 2,1 s, efter två vardagsklipp om tvätt. Mallen steg 3: starkaste bilden först, ansikte direkt. Öppna på grimasen eller ha den inom 1 s, och korta första meningen så att "Men skorna då?" kommer före 2 s, t.ex. "Tröjan tvättar du direkt. Men skorna då?". Orden i första raden ska ha en bild som inte säger emot: tröjan i maskinen får komma som andra klipp.
2. **krav** – 0–5 s – Inget löfte om en lösning; den första antydan kommer vid 11,1 s (regel 3). "Det står ingen lösning runt hörnet" är skälet att scrolla. Lägg ett kort löfte direkt efter svaret om hallen eller efter "Och gymväskan?", t.ex. att båda går att fräscha upp utan tvättmaskin.
3. **krav** – 3,2–11,1 s – "De har svettats med dig, och så får de stå i hallen" tar drygt 4 s utan ny information, och "med allt kvar i" är oklart när tröjan redan är tvättad (regel 9 och 11). Korta mitten och säg konkret vad som blir kvar, nämligen lukten, t.ex. "Den drar du bara igen, och lukten får stanna." Använd orden du får tillbaka till löftet i punkt 2, så att längden inte växer (högst 76 ord, helst ca 70).
4. **gärna** – 14,6–28 s – Efter demon kommer ingen ny fråga eller ny anledning att stanna; produkt, efteråt, delning och slutbild är halva videon (regel 11). Korta produktdelen eller lägg in en liten överraskning (regel 8). Säg bara sådant vi har klipp till (kepsklippet går inte att hämta). "Sen kan du ta av dig skorna …" är efteråt-bilden och ska vara kvar.
5. **krav** – ordlistan – Samma två AI-klipp bär för mycket: gymväskeklippet vid 8,2, 9,6, 12,5 och 22,5 s och kvinnomontaget vid 2,1, 5,4 och 24,1 s. "Ny bild ska vara ny" (§4). Högst två gånger per källklipp, med olika utsnitt. Andra val för skor och spray: `Flera-par-träningsskor-sprayas-i-hallen-20261009-143712.mp4`, `avraz-move-grundaren-luktar-pa-skor-20261225-032.mp4` (reaktion) och `trybe-okand-svarta-skor-utdrag.mp4`. Carolinas klipp har inbränd text och kan strykas ur raden 22,5 s.

**Till produktionen:** titta på kontaktark av `ai-move-kvinna-sprayar-sko-kavaj-jeans.mp4` och gymväskeklippet före bygget: ingen flaska före 11,1 s, och grimasen måste synas tydligt i mobilen.

## Creative Director – video runda 1 (2027-01-02)
**Beslut:** revision, till: produktion (`v2/`, levereras utan ny granskning; v1 laddas inte upp)
**Betyg:** belöning 6 · förväntan 6 · hook 7 · delbarhet 5 → 6/10
Inga brott mot förbuden. Texten följer rösten ordagrant, ingen flaska före 11,3 s, ljud −15,0 LUFS, säkra ytor OK. Tempot, tjejrösten och öppningen håller. Felen gäller bild mot röst och två ställen där tempot stannar. Allt går att lösa med material vi har. Rösten görs inte om.

**Feedback** (produktionen bockar av):
1. **krav** – 21,5–23,0 s – Mannen grimaserar medan han sprayar skon med en flaska (flaskan kommer in ca 22,0). Det läses som att sprayen luktar illa eller inte hjälper, och sista bilden före slutbilden säger emot produkten (§4, *Bilden matchar ordet*). Använd `ai-move-man-luktar-pa-sko-1080.mp4` från 0,0 till 1,5 (luktar på skon, drar undan i avsmak), med annat utsnitt än hooken. Klipp före ca 1,9 s i källan, då han tar flaskan. Det ger också en loop till öppningen.
2. **krav** – 20,0–21,5 s – AI-stillbilden visar herrskor under ett skrivbord och någons ben på kontoret. Den läses inte som en gymväska (§4). Använd `assets/images/lifestyle/ai-move-gymvaska-kontor.jpg` (svart väska som i omklädningsrummet, handduk och vattenflaska), beskuren tätt på väskan så att kontorsskorna faller utanför, med långsam inzoomning.
3. **krav** – 6,1–7,0 s – "Den drar du bara igen" visar ett skåp, en nyckel och en orange flaska som kan läsas som en annan spray. Väskan försvinner mitt i meningen om den. Stryk skåpklippet och låt omklädningsrumsklippet löpa 4,7–7,0 så att hon drar i blixtlåset (börja vid ca 4,0 i källan eller sänk hastigheten så att klippet räcker). Ingen flaska i utsnittet.
4. **krav** – 17,6–20,0 s – 2,4 s av i stort sett samma bild (strumpfot), mitt i en video som beställdes med snabba klipp (§4, ny bild var 1–2 s). Låt den gå högst ca 1,4 s och byt vid "utan en tanke" till ett tydligt närmare utsnitt eller ett annat klipp där någon går eller sitter utan skor.
5. **gärna** – 15,2–16,2 s – Skorna täcker hela ansiktet i 0,7 s, så reaktionen syns inte. Välj en sekund i `…-032.mp4` där ansiktet syns efter att han luktat och ser nöjd eller neutral ut. Finns ingen: behåll.
6. **gärna** – 23,0–26,1 s – Packshotens etikett har en silverplomb som ser ut att spräcka etiketten och skär i "RESET" (§4, läsbar etikett). Byt till en ren Move-packshot om en finns, med hela korken i bild.

**Bättre material vore** (inget krav för v2): en filmad gymväska som dras igen och öppnas med en reaktion, gymskor i stället för herrskor i spraybilderna, och samma skopar genom hela videon.

**Efter v2:** delbarheten är den svagaste delen (delningsraden kommer först vid 20 s). Den ändras inte nu, eftersom den kräver ny röst.

## v2 – efter videorunda 1

**Drive:** `1 Utkast` `move_men-skorna-da.mp4`, id 1gomMpFtNRjB5zTkLqfekR2ZI3fJnWWfU (v1 laddades inte upp).
Bygg: `python3 ads/052-men-skorna-da/v2/make.py && tools/hyperframes/render.sh ads/052-men-skorna-da/v2`. 26,1 s, −15 LUFS, samma röst och text. AI-märks. v1 är oförändrad (ordlistan ovan gäller v1, ändringarna nedan gäller v2).

1. ✔ 21,5–23,0 s: mannen luktar på skon och drar undan i avsmak (`ai-move-man-…` 0,0–1,5, annat utsnitt än hooken), ingen flaska.
2. ✔ 20,0–21,5 s: `ai-move-gymvaska-kontor.jpg`, tätt på väskan, kontorsskorna utanför, långsam inzoomning. Texten ligger under korken (y 1150).
3. ✔ 6,1–7,0 s: skåpklippet struket. Omklädningsrumsklippet löper 4,7–7,0 (källan från 4,2 s, 0,78×) och hon drar igen blixtlåset; ingen flaska i utsnittet.
4. ✔ 17,6–20,0 s: strumpfoten 1,2 s, vid "utan en tanke" (18,8 s) ett tydligt närmare utsnitt.
5. ✔ 15,2–16,2 s: `…-032.mp4` från 1,55 s i halv fart (mellanbilder), ansiktet syns och han ser neutral ut.
6. ✔ Slutbilden: ren packshot `ai-move-narbild.jpg` med hel kork och läsbar etikett (bilden är använd många gånger, men är den rena Move-packshoten).

## v3 – nytt uttal av "Reset Move" (önskemål från appen 2027-01-02)
Önskemål: "rösten säger reset move på fel sätt Det ska vara reset kan du ändra den rösten bara".

**Drive:** `1 Utkast` `move_men-skorna-da_v3.mp4`, id 150997tdhyi60K_jVd-ACQIipoSOELrlq. v2 är inte flyttad.
Bygg: `python3 ads/052-men-skorna-da/v3/make.py && tools/hyperframes/render.sh ads/052-men-skorna-da/v3`. 26,2 s, −15 LUFS.

- Bara de två meningarna med namnet är utbytta ("Reset Move tar bort dålig lukt" och "Beställ Reset Move idag"). Samma röst (Elin) och inställningar, namnet skrivet `Ri-sett Moov`: `assets/audio/voiceover/reset-052-v3-elin-namnet.mp3` (även i `12 Röster`). Övrig röst, klipp och text som v2.
- Talkontroll: originalet hördes otydligt (turbo: "Recet moves" / "Reset moves", låg säkerhet), den nya tagningen tydligt "Reset Move". Uppmätt efteråt med `tools/uttal.py`: v2 "Räsett" på båda ställena (F1 ca 620), v3 rätt på båda (F1 332 och 402).
