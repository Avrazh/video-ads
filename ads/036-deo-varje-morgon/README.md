# 036 – Deo varje morgon (WEAR, viral)

**Annonsens namn:** Deo varje morgon – kavajen har aldrig fått någon
**Produkt:** Reset Wear · **Typ:** viral (hela mallen) · **Status:** manus – godkänt av Avraz 2026-12-22, redo för material och bygge
**Målgrupp:** kontorsarbetaren med kavaj och jeans, gärna 45–65 (fina plagg, kappan)
**Vinkel:** Deodorant för kläderna (bank §2), problemet "kavajen går i tvätten fast den bara luktar" (bank §1)
**Koncept (vridningen):** Varje morgon får kroppen dusch och deo. Kavajen du tar på dig efteråt får ingenting – och när den luktar åker den i tvätten. Ge den det du ger dig själv: en deodorant för kläderna. Tittarens morgonrutin är huvudpersonen; Reset kommer som den oväntade, självklara lösningen.

## Mallen
| Steg | Innehåll |
|---|---|
| 1. Belöning | **Igenkänning** (morgonrutinen, kavajen som åker i tvätten) + **nytta** (tre steg: spraya, låt torka, häng tillbaka) + lite **underhållning** (deon/kavajen-skämtet). Reset levererar nyttan och efteråt-bilden ("kliver in på mötet utan en tanke"). |
| 2. Förväntan | "Men kavajen, när fick den något senast?" (2,8 s) – öppen fråga, besvaras med "en deodorant för kläderna" (13–14 s). Fråga 2 öppnas direkt efter (regel 12): "Reset Wear, i tre steg." – vilka tre? |
| 3. Hook (0–3 s) | "Du duschar varje morgon, och tar deo." – rörelse (deo under armen framför spegeln) + text från första bildrutan. Inre mening: "Jag tar hand om mig själv – men kavajen…" |
| 4. Delbarhet | "Skicka till den som aldrig glömmer deon, men alltid kavajen." (röst + text, 27–31 s) – vänligt skämt man skickar till kollegan/sambon. |
| 5. Förtroende | Avraz egna klipp med riktig flaska, den fasta effektmeningen, slutbildens "60 dagars pengarna-tillbaka-garanti". |
| 6. CTA | Röst: "Beställ Reset Wear idag." Slutbild: logga · RESET WEAR · "Tar bort dålig lukt och fräschar upp." · "Spara upp till 45 % med paket" · "Beställ på resetlabs.se" · "60 dagars pengarna-tillbaka-garanti". Beskrivning: "Länk i bion 👆". |

**Efteråt som säljer (regel 13):** att kliva in på mötet i kavajen utan en tanke. **Lov att skryta (regel 14):** den som delar säger "jag tar hand om det jag äger". **Manusregler som används:** 1 (fråga), 2 (det man gör: tvättar), 4 (myt: den är inte smutsig, den luktar bara), 7 (tre steg), 9 (levande verb: "åker i tvätten", "kliver in"), 10 (skicka + skäl), 11, 12, 13. **Saknas:** 5 (inget konkret tal – vattenhalten fick inte plats), 6 (grundaren nämns inte i rösten), "tvätta när det är smutsigt" (ströks för längden; "den är inte smutsig, den luktar bara" bär samma ärlighet).

## Varför just detta
- **Lärdomarna:** "Deodorant för kläderna" + en produkt (Wear) + konkreta plagg + tre enkla steg säljer bäst (E01: 7 köp, CPA 338 kr). Manuset har alla fyra: Wear ensam, kavajen/jeansen/kappan, tre numrerade steg, och deodorant-jämförelsen som hela konceptet. Publiken är 45+ → kavaj, kappa, möte.
- **Inte gjort:** vinkeln finns bara i E01 (extern) och 028 (hook "Samma kappa. I flera år.", identitet). Ingen annons har byggt jämförelsen på morgonrutinen (dusch + deo → kavajen). Ny hook, nytt koncept.
- **Bortvalda förslag:**
  - *"Varför tvättar jag ens den här?"* (bankens favorit, vid tvättmaskinen) – stark, men kräver en person som talar in i kameran och bär t-shirt snarare än Wear-plagg; följer inte lärdomen om deodorant-vinkeln lika tydligt. Uppskattat 6/10. Spara till ett tillfälle då Avraz kan filma.
  - *Kunskapshook "Kemtvätt är inte torrt"* (fakta i banken) – kemtvätt är redan gjort (004) och faktat kräver mer förklaring än 25 s ger. Uppskattat 5/10.

## Röstmanus (exakt som det skickades till ElevenLabs)
Peter (`oJEeOXECH9V31Oci9WHK`), `eleven_v4`, `language_code: sv`, stability 0.4, similarity_boost 0.75, style 0.1, speed 1.2, `mp3_44100_192`.
```
Du duschar varje morgon, och tar deo. Men kavajen, när fick den något senast? Den är inte smutsig, den luktar bara. Ändå åker den i tvätten. Ge den det du ger dig själv, en deodorant för kläderna. Reset Wear, i tre steg. Spraya kavajen, jeansen eller kappan. Låt torka. Häng tillbaka. Tar bort dålig lukt, och fräschar upp. Du kliver in på mötet utan en tanke. Skicka till den som aldrig glömmer deon, men alltid kavajen. Beställ Reset Wear idag.
```
Fonetisk reserv om uttalet haltar: `Ri-sett Wär` · `dé-o` / `dé-on`.

**Tagningar:** två tagningar (33,6 s och 34,0 s). **Tagning 1 vald** (`v1/röst.mp3`): kortast, och alla 17 tystnader ligger på meningsgränserna i manuset (inga extra pauser eller tappade ord). Ordtider: `v1/röst-ord.json` (ElevenLabs teckentider; de ligger ca 0,3 s efter ljudet – använd tystnaderna nedan för klippen).
**⚠️ Inte kontrollerad med tal-till-text:** stable-ts kunde inte installeras (torch blockeras av proxyn) och ElevenLabs-nyckeln saknar behörighet för speech-to-text. Kontrollen är ElevenLabs tidsstämplar + silencedetect. Lyssna särskilt på **"deo"/"deon"**, **"Reset Wear"** och **"kavajen"** före godkännande. (Två tidigare, längre manus gav 52 s och 35,5 s och kastades.)
Nivå: −20,1 LUFS rå → normaliseras till −15 vid bygget.

## Ordlista
Tider från tagning 1 (silencedetect). Pauserna kortas vid bygget (ca 6 s pauser totalt → ca 28 s färdig video). Ingen flaska i bild före 12,6 s.

| Tid (s) | Röst = text i bild | Bild | Material |
|---|---|---|---|
| 0,00–2,29 | Du duschar varje morgon, och tar deo. | Man i badrummet framför spegeln, rullar/sprayar deo under armen | **Saknas** – Pexels: "man applying deodorant bathroom mirror" (stående) |
| 2,79–5,57 | Men kavajen, när fick den något senast? | Kavaj hänger på krok, långsam inzoomning | Finns: `assets/images/lifestyle/ai-wear-kavaj-pa-krok.jpg` |
| 6,00–8,25 | Den är inte smutsig, den luktar bara. | Någon luktar på kavajens krage | Finns: `avraz-wear-beige-luktar-och-sprayar.mp4` (bara början, innan flaskan syns) eller `avraz-wear-luktar-pa-brun-rock.mp4` |
| 8,71–10,17 | Ändå åker den i tvätten. | Kavajen stoppas in i tvättmaskinen | Finns: `ai-man-kavaj-i-tvattmaskin-tar-ut.mp4` 0–4 s |
| 10,67–12,23 | Ge den det du ger dig själv, | Deon ställs tillbaka på hyllan / handen med deon (samma man som i hooken) | **Saknas** – samma Pexels-klipp som hooken, annat utsnitt |
| 12,61–14,10 | en deodorant för kläderna. | WEAR-flaskan hålls fram mot kameran (första gången flaskan syns) | Finns: `avraz-wear-flaska-mot-kameran.mp4` |
| 14,52–16,40 | Reset Wear, i tre steg. | Flaskan mot kavajen, "1 · 2 · 3" | Finns: `ai-wear-flaska-pa-kavaj.jpg` eller fortsättning av `avraz-wear-flaska-mot-kameran.mp4` |
| 16,84–18,10 | Spraya kavajen, | Sprayar grå kavaj | Finns: `avraz-wear-sprayar-gra-kavaj.mp4` |
| 18,10–19,33 | jeansen eller kappan. | Sprayar jeans (motljus, synligt moln) → kvinna sprayar kappa | Finns: `avraz-wear-sprayar-jeans-motljus.mp4` 4–5 s · `ai-wear-kvinna-sprayar-kappa-gar-ut.mp4` 0–2 s |
| 19,80–20,57 | Låt torka. | Kavaj hänger stilla på galge | Finns: `ai-wear-kladhangare.jpg` eller `stock-kappor-pa-tragalgar.mp4` (720p) |
| 20,96–21,75 | Häng tillbaka. | Kavajen hängs tillbaka | Finns: `avraz-wear-sprayar-och-luktar-gra-kavaj.mp4` (slutet) |
| 22,12–24,28 | Tar bort dålig lukt, och fräschar upp. | Luktar på kavajen och ler | Finns: `avraz-wear-ler-mot-flaskan.mp4` eller `ai-sov-kvinna-luktar-pa-ermen.mp4` 5–10 s (tröja, inte kavaj) |
| 24,64–27,04 | Du kliver in på mötet utan en tanke. | Person i kavaj kliver in i mötesrum, hälsar, självsäker | **Saknas** – Pexels: "man in blazer walking into meeting room" / "businesswoman entering office meeting". Nödlösning: `avraz-wear-beige-over-axeln-ler.mp4` (nästan rätt – inget möte) |
| 27,43–29,60 | Skicka till den som aldrig glömmer deon, | Deon i handen framför spegeln (loopar mot hooken) | **Saknas** – samma Pexels-klipp som hooken |
| 29,60–31,22 | men alltid kavajen. | Kavajen ensam på kroken | Finns: `ai-wear-kavaj-pa-krok.jpg` |
| 31,60–33,20 | Beställ Reset Wear idag. | Slutbild med WEAR-flaskan och slutbildstexten | Finns: `ai-wear-flaska-pa-marinbla.jpg` / `ai-4-pack-lika-stora.jpg` |

**Saknas i materialet (2 klipp):**
1. Deo-klippet (används tre gånger: 0 s, 10,7 s, 27,4 s). Sök på Pexels: "man applying deodorant mirror", "woman deodorant morning routine". OpenArt-prompt om Pexels inte räcker: *"Man 45–55 i vit skjorta framför badrumsspegeln på morgonen, rullar deodorant under armen och ställer tillbaka den på hyllan, mjukt morgonljus, 9:16, lugn kamera, ingen text, ingen RESET-flaska."* (2–3 varianter, även en kvinna.)
2. Mötesklippet (24,6 s). Pexels: "man blazer enters meeting room", "confident businessman walking office". OpenArt: *"Man 45–55 i mörk kavaj öppnar en glasdörr och kliver in i ett ljust mötesrum, ler och nickar mot kollegorna, 9:16, lugn kamera, ingen text."*

## Videolängd
Rösten: **33,6 s** (tagning 1). Med kortade pauser ca 28 s.

## Uppskattat betyg
Belöning 6/10 · Förväntan 6/10 · Hook 7/10 · Delbarhet 6/10 → **Viralitetspotential 6/10** (som köpannons för Meta troligen bättre: den följer det vinnande E01-receptet).
Kunde höja det:
- Avraz i bild: deo under armen, sedan näsan i kavajen och en blick in i kameran – äkta person i stället för stock höjer hook och förtroende.
- Ett konkret tal (regel 5), t.ex. "Reset Wear är nästan nittiofyra procent vatten" – ströks för längden.
- En reaktion (någon luktar och blir förvånad) som bevis efter "fräschar upp".
- Kortare: stryk "Ändå åker den i tvätten." om videon känns lång (−1,5 s), men då försvinner "det tittaren gör i dag".
