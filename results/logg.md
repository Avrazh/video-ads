# RESET – logg: annonsregister, resultat och lärdomar

Det gemensamma minnet mellan sessioner. Läs **Pågående** och **Annonsregistret** i början av varje session. Uppdatera när något blir klart, levereras eller testas.
Senast uppdaterad 2027-01-02.

## Pågående och öppna uppgifter
- **Ny mappstruktur i Drive (Avraz, 2026-12-31):** fem mappar under `Video`, organiskt och betalt var för sig (`CLAUDE.md`, *Struktur* och *Betalda annonser*). 12 använda annonser flyttade till `5 Betalt – använda i Meta`; de åtta namnlösa `.mov`-filerna är Trybe-videor (parade med Meta på exakt längd) och heter nu `trybe_<namn>_<trybe-id>.mov`. Avraz byter själv namn på de tre gamla mapparna. De lösa videorna i `Video` är sorterade 31 dec. Kvar: `VetenskapsAds` (åtta Wear-videor `Vetenskapen-H01`–`H08`, samma film med olika öppningar) – Avraz stämmer av med sin bror vilka som ska till `4 Betalt – redo`.
- **Meta (läst 2026-12-31 och 2027-01-01, oförändrat):** alla annonser är pausade, inget spenderat efter perioden 28 nov–4 dec. Kampanjen `Sverige - test 1` är fortfarande på med 200 kr/dag. Inför nästa test: Avraz räknar ut vad ett köp får kosta (snittorder ca 433 kr).
- **`00 Inkorg` (31 dec):** `restaurangen_version2.mp4` och `Unken-film-v2.mp4` är exakta kopior av E12 och E10 i `1 Utkast` (samma md5). Färdiga videor, klipps inte in; kopiorna i inkorgen kan raderas.
- **Klippregister (Avraz, 2026-12-27):** fasta fält i `assets/KATALOG.md`, sökbart med `tools/materialsok.py`. Alla mappar under `Annons material` utom Röster är inlagda (1 jan: två HOME-klipp med hund inlagda, flyttade till `08 Hemmet`; flaskans etikett är grön men texten förvanskad). Lösa färdiga videor i `Annons material`: `Wear_kappa_behover_klippas.mp4` (utkast med platshållare, ska inte ut) och en variant av E11.
- **Appen Videoflöde (Avraz, 2026-12-31):** i drift sedan 2 jan (`tools/videoflode/README.md`), öppnas utan Google-inloggning. Den dagliga uppgiften sköter önskemål, data och förhandsversioner. Uppladdning till Utkast och inspelade önskemål är i drift (2 jan, provat mot riktiga Drive). Kontrollera första körningen med appen (2 jan) och det första riktiga önskemålet.
- **Annonsförslag:** första gången söndag 3 jan (`creative-director.md` §3).
- **Veckogenomgång 2026-12-27 (Creative Director):** resultatanalysen står under *Lärdomar, organiskt* (§2). Kort: av videorna med annons-id har de två mormor/tradition-videorna (031, 018) längst tittartid; TikTok-visningarna är ungefär lika för allt, så jämför tittartid; inga delningar sedan 21 dec. Nästa genomgång: 032 och 035–039 har då gått ut, och 033 har en veckas siffror.
  - Nya regler i `regler.md`: ingen bild mot rösten, ny bild ska vara ny (§4), produktdelen kräver också en ny anledning att stanna (regel 11), `turbo` vid tveksamt ord (§6). Banken: 041 och 045 förda in, ny hook och nytt format.
  - Städat: klara punkter om 036–040, 042, 045 och agenternas tillblivelse är borttagna ur Pågående (registret och annonsernas README har dem).
- **Buffer** (godkänd ordning av Avraz 2026-12-24: en om dagen, lägg in så fort en plats blir ledig; 10 platser, var video tar två). Instagram `6b2ae71901be4a856cb995b6` (reel, `shouldShareToFeed`), TikTok `6b2ae76c01be4a856cb9a0e9` (`isBrandOrganic`); `customScheduled`, `automatic`. Kolla `list_posts` först så inget läggs dubbelt.
  - Schemalagt: 031 v2 mån 28 dec 12.00 (hooktest, Avraz 2026-12-28) · 036 mån 28 dec 20.30 · 039 tis 29 dec 12.00 · 046 v3 tis 29 dec 20.30 (Avraz bad om den dagen, därför två samma dag; AI-märkt) · 038 ons 30 dec 12.00 (v5 Instagram, v3 TikTok) · 048 v1 ons 30 dec 20.30 (Avraz ville ha den tidigare) · 037 lör 9 jan 12.00 (bytt plats med 049, Avraz 30 dec) · 040 v3 fre 1 jan 12.00 · 035 lör 2 jan 12.00 (flyttad från 30 dec) · 041 v2 sön 3 jan 12.00 · 047 v2 tis 5 jan 20.30 · 042 v2 tors 7 jan 20.30 · 049 v1 lör 9 jan 12.00 · 050 v1 tis 12 jan 20.30 (alla utom 041 AI-märkta). 041 ligger före 042, så att inte två faktavideor kommer i rad.
  - **038, test med rabattkod (Avraz, 2026-12-28):** v5 bara på Instagram, v3 på TikTok, båda ons 30 dec 12.00. Avraz skapar koden vid första kommentaren och skickar den själv. Lägg aldrig in `GAMMAL-anvand-inte…v4` (fel uttal, ligger i `2 Organiskt – redo`). Mät efter en vecka (README:n).
  - Buffer tog emot 11 och 12 schemalagda inlägg 28 dec, så gränsen 10 verkar gälla per kanal, inte totalt.
  - Allt i `2 Organiskt – redo` är schemalagt 28 dec på kvällen: 10 inlägg per kanal, och 049 och 050 lades in 29 dec på kvällen, så kön är full till 30 dec 12.00. Lediga dagar för nya videor: 4, 6, 8, 10 och 11 jan, och från 13 jan.
  - 30 dec morgon: 039 och 046 ute och flyttade till `3 Organiskt – publicerat`. Båda kanalerna har 10/10, så E08 (4 jan) och 051 (6 jan) läggs in vid nästa körning, när 038 och 048 gått ut. Inget nytt manus 30 dec: sex obyggda väntar.
  - 31 dec morgon: 038 och 048 ute och flyttade till `3 Organiskt – publicerat`. E08 (4 jan 12.00) och 051 v4 (6 jan 12.00) inlagda, båda AI-märkta; kön är full (10/10) tills 049 gått ut 31 dec 11.00. Nästa lediga dagar: 8, 10, 11 jan och från 13 jan, men allt godkänt är inlagt.
  - 1 jan morgon: 049 ute och flyttad till `3 Organiskt – publicerat`. Allt godkänt i `2 Organiskt – redo` är schemalagt (utom `GAMMAL-anvand-inte…`), 9 av 10 platser per kanal. Inget nytt manus: sex obyggda väntar, inget godkänt att bygga.
  - 2 jan morgon: 040 ute och flyttad till `3`. 8 av 10 platser per kanal; allt godkänt är inlagt. Inget nytt manus: sex väntar, inget godkänt att bygga. TikTok visade bara 42 visningar för 040 efter ett dygn (normalt ca 800) – kolla igen.
  - 30 dec (Avraz): 049 flyttad till 31 dec 11.00 och 037 till 9 jan 12.00.
  - Musik: Buffer kan bara söka låtar till Instagram om kontot är kopplat via Facebook-inloggning, det är det inte. Avraz lägger ev. till musik själv i kön; byt inte ut eller ändra 047 och 048 utan att kolla det.
- **Nytt i `1 Utkast` (2 jan):** `Wear efter restaurang.mp4` (14JcMRiRxem6pRyqUfRFfo2C9YyD66Vbo) har platshållartexten ”dina iPhone-klipp” i bild ca 24–33 s och ska inte ut så; `Reset-Wear-Vetenskapen-H01-9x16.mp4`.
- **Utkast i `1 Utkast` som väntar på Avraz:** 045 v2, 029 v2, E10–E14. ChatGPT:s chattvideo `wear_mormors-kappa-chat_v1.mp4` (7/10, bör kortas). Högst en chattvideo i veckan.
- **Manus som väntar på Avraz:** 043, 044 (godkända av CD där det står i README:n; 043 behöver pris och sko till hooken, högst fem hashtags; 044 spelar Avraz in replikerna till). I `Manus` låg 26 dec åtta obyggda, inget godkänt, bl.a. `2026-12-24_RESET-NIGHT_Hotell-i-kvall_v2.pdf`.
- **044 väntar på material (29 dec):** manuset är godkänt, men `pappa.m4a` och `tjej.m4a` saknas (instruktion i README:n). E06 är redan publicerad med samma skämt. Inget nytt manus 29 dec: fler än två väntar.
- **Daglig uppgift** `trig_012y5c3xHS4RDFNx3AxmmaNS` (varje dag kl. 08.00; söndagar även CD:s veckogenomgång och städning). `produktion` kör alltid Sonnet 5.6; `manusforfattare` och `creative-director` ärver modellen (Avraz, 2026-12-22). Den dagliga uppgiften slår ihop sin PR; bara CD ändrar `regler.md` och `bank.md`, ingen ändrar `CLAUDE.md`, `.claude/` eller `tools/`.
- **Klippbanken** (Avraz, 2026-12-25): 46 klipp WEAR och MOVE i Drive `Spray in action/2026-12-25 – …`, `grep 20261225 assets/KATALOG.md`. Prioritera dem. `tools/materialsok.py` ser dem först när de importerats.
- **Förslag från produktionen:** (1) be om AI-klipp i riktig 1080p, Real-ESRGAN förvanskar etiketter och ansikten; (2) kör `md5sum` mot `assets/video/footage/` före import från Drive; (3) låt texterna i `make.py` starta en halv bildruta tidigare (`half()` i 036 v3).
- **HOME-flaskan är alltid 100 ml** (Avraz, 2026-12-27), även om etiketten på vissa produktfoton visar 200 ml – fråga inte igen. Etikettfärger: se `CLAUDE.md`, *RESET*. `ai-home-soffa.jpg` (förvanskad etikett) och `ai-home-hand-sprayar-soffkudde.mp4` (fel flaska) ska inte användas som produktbild.
- **Drive `12 Röster`:** radera dubbletten `DUBBLETT-radera-reset-036-v1-peter-v4.mp3` (1i779S6EFG58UfBUBrsseVMfih17xkRZu).
- **Materialönskemål för nya versioner:** 031 riktigt klipp där någon borstar kläder · 033 v4 riktig gymväska, tydligare "Svett" och "Låt torka" · 034 kavaj vid julbordet med luktgrimas (OpenArt: "Man i mörk kavaj sitter vid dukat julbord med ljus, luktar på kavajärmen och grimaserar lätt, 9:16, lugn kamera, ingen text.") · 030 AI-bild på loppor.
- Manus som inte är byggda: "Va? Finns det en spray för luktande skor?" och Trybe V16 "Hemmets lukt". · 023 grundarvideon.
- Hundmanuset med Jenna ska spelas in igen med Elise (måste läggas till från röstbiblioteket).
- Fyll i registret: status, plattform och distribution för de annonser där det står "?".
- Spara COSMOS-intyget för Polyfix (Krahn) och Polyfix tekniska datablad. · Avas mejl från 11 december.
- **052 Men skorna då?** (2 jan): CD video runda 1: revision till produktion, 6/10. v2 med alla punkter ligger i `1 Utkast` (2 jan). Förslagen till banken är införda (problem och delningsrad).
- **051 Svenskbiten:** CD video runda 1 (29 dec): revision till produktion, 5/10. v2 rättar suddbanden 2,6–4,7, den inklistrade bullen och den oskarpa bilden 18,5–21,8, och levereras utan ny granskning. Feedbacken står i README:n.
- **Förslag från produktionen (051):** vi saknar musik med rättigheter för annonser. Manus som bygger på musik behöver en licensierad fil i Drive, eller att Avraz lägger till en låt vid publicering.

## 1. Annonsregister
En rad per annons. Ny annons eller version → uppdatera raden. Detaljer i `ads/NNN-…/README.md`.
**ID:** `001`–`999` = våra egna (i `ads/`) · `T01…` = Trybe-kreatörer · `E01…` = andra annonser (inte byggda i repot).
**Status:** manus · väntar på material · utkast · schemalagd · publicerad · pausad. Godkännande sker i Drive (`CLAUDE.md`, *Godkännande och feedback*): manus-PDF i `Godkända för produktion`, video i `3 Organiskt – publicerat`. **Distribution:** organisk · betald (Meta-namn inom parentes) · organisk + betald · ? = inte känt.

| ID | Datum | Produkt | Koncept | Hook | Status | Plattform | Distribution |
|---|---|---|---|---|---|---|---|
| 001 | ≤ 2026-11-10 | Alla | Pengar – varje tvätt kostar | "Du tvättar bort pengar." | klar (v7) | ? | ? |
| 002 | ≤ 2026-11-10 | Move | Luktmonstret – pinsam igenkänning | "Ingen vågar säga det till dig…" | v2 behöver röst | ? | ? |
| 003 | ≤ 2026-11-10 | Move | Huskur-myt: bikarbonat | "Luktar dina skor? Alla säger samma sak: häll i bikarbonat." | klar (v5) | ? | ? |
| 004 | ≤ 2026-11-10 | Wear | Sluta kemtvätta | "Sluta kemtvätta dina kavajer." | klar (v2) | ? | ? |
| 005 | ≤ 2026-11-10 | Home | Svärmor på besök | "Vad är det som doftar här?" | klar (v3) | ? | ? |
| 006 | ≤ 2026-11-10 | Wear | Mitt emellan-kläderna (Avraz egen röst) | "Det finns kläder som behöver tvättas… och kläder som är mitt emellan." | klar (v1) | ? | ? |
| 007 | ≤ 2026-11-10 | Move | POV gymväskan | "POV: du öppnar gymväskan från i går" | klar (v1) | ? | ? |
| 008 | ≤ 2026-11-10 | Wear | POV sen | "POV: du är sen och hinner inte tvätta" | klar (v1) | ? | ? |
| 009 | ≤ 2026-11-10 | Move | "ALLTSÅ!?" fotbollsfamiljen | "ALLTSÅ!? Det fungerar" | klar (v1) | ? | ? |
| 010 | ≤ 2026-11-10 | Wear | Kunskapshook: jorden som fotboll | "Allt vatten på jorden får plats i en matsked" | utkast (hook) | – | – |
| 011 | ≤ 2026-11-10 | Move | AI-makro: lukten försvinner | "Så här ser det ut när lukten försvinner" | klar (v1) | ? | ? |
| 012 | ≤ 2026-11-10 | Home | Soffan mellan gångerna | Djuptvätt-hook | klar (v1) | ? | ? |
| 013 | ≤ 2026-11-10 | Move | Kunskapshook: svett luktar inte | "Svett luktar inte" | klar (v2) | Meta | betald (Reset_svettinteluktar) |
| 014 | ≤ 2026-11-10 | Wear | Grundaren vid klädstället | Grundaren pratar om kavajerna | klar (v2) | ? | ? |
| 015 | ≤ 2026-11-10 | Wear | Ull och kappa tål inte tvätt | "Ulltröjan och kappan mår bäst av att inte tvättas." | klar (v1) | ? | ? |
| 016 | ≤ 2026-11-10 | Wear | Naturdokumentär | "Här ser vi hanen… i sitt naturliga habitat." | klar (v1) | ? | ? |
| 017 | ≤ 2026-11-10 | Move | 5 tips – nummer 5 tar 5 sekunder | "Vågar du ta av dig skorna… inför andra?" | klar (v4) | ? | ? |
| 018 | ≤ 2026-11-10 | Wear | Snötvätt – tradition | "Det här kallas snötvätt." | klar (v3) | Meta | betald (Wear_snötvätt) |
| 019 | ≤ 2026-11-10 | Night | Vaknar klockan tre | "Vaknar du också klockan tre på natten?" | klar (v1) | Meta | betald (Night_vaknarduklockan3) |
| 020 | ≤ 2026-11-10 | Wear | Stolen – kvinnan i klädberget | "Hon har inte tvättat på två veckor." | klar (v3) | ? | ? |
| 021 | ≤ 2026-11-10 | Wear | Varumärke: minimalistisk loop | "Ta. Använd. Häng tillbaka." | klar (v3) | ? | ? |
| 022 | ≤ 2026-11-10 | Wear | After work: tvättiden | "Fredag. After work. Alla skrattar…" | klar (v7) | Meta | betald, v6 (Wear_tvättid) |
| 023 | 2026-11-12 | Alla | Grundaren: tre frågor | "3 frågor jag får mest" | manus | – | – |
| 024 | 2026-11-13 | Move | Huskur: lök i skorna | "POV: du googlade 'luktande skor'" | klar (v2) | ? | ? |
| 025 | 2026-11-13 | Wear | Rädda kavajen efter festen | Kavajen på väg in i tvättmaskinen → "STOPP." | klar (v1) | ? | ? |
| 026 | 2026-11-16 | Wear | Plaggen ingen tvättar | "Här är plaggen nästan ingen tvättar." | klar (v1) | Meta | betald (troligen i `Flexible ads 8 videos + 2 bilder`, 20 kr för alla tio) |
| 027 | 2026-11-30 | Wear | Sovande lukt | Luktar på ärmen: "Den luktade ju inte i morse." | klar (v2) | Meta | betald (knappt budget) |
| 028 | 2026-12-16 | Wear | Köpannons: kappan i tio år (Trybe V12/V02) | "Samma kappa. I tio år." | klar (v4) | ? | ? |
| 029 | 2026-12-19 | Wear | Vinted – second hand-lukten (Trybe V01) | Drömfyndet luktar någon annans garderob | klar (v2) | ? | ? |
| 030 | 2026-12-19 | Wear | Kunskapshook: loppis kommer från loppor | "Loppis kommer från ordet loppor. Men varför?" | klar (v3) | ? | ? |
| 031 | 2026-12-20 | Wear | Mormors tre knep | "Mormor tvättade aldrig sin vinterkappa." | publicerad 23 dec (v1); v2 publicerad 28 dec 12.00 (hooktest B, AI-märkt: ”Vad visste mormor om kläder som vi har glömt?”; jämför snittid med v1, ledtråd och inte bevis – v1 gick ut 23 dec) | Instagram, TikTok | organisk |
| 032 | 2026-12-21 | Alla | Supercut av Trybe-kreatörer | v2: "Jag tänkte att jag skulle lura min sambo." | publicerad 27 dec (v2) | Instagram, TikTok | organisk |
| 033 | 2026-12-21 | Move | Tyst montage för löpare | "Lukta aldrig på dina löparskor." | publicerad 26 dec (v3), v4 öppen | Instagram, TikTok | organisk |
| 034 | 2026-12-21 | Wear | Julbordet i kavajen (daglig) | "Varför luktar kavajen julbord dagen efter?" | publicerad 25 dec (v1) | Instagram, TikTok | organisk |
| 035 | 2026-12-22 | Wear | Erkännandet – vi sniffar alla på kläderna (daglig) | "Du sniffar på kläderna innan du tar på dig dem. Vi vet." | schemalagd 2 jan 12.00 (v1) | Instagram, TikTok | organisk |
| 036 | 2026-12-22 | Wear | Varför tvättar jag ens den här? – ulltröjan vid maskinen, tre steg (manusagenten) | "Varför tvättar jag ens den här?" | publicerad 28 dec (v3) | Instagram, TikTok | organisk |
| 037 | 2026-12-23 | Wear | Tre dagar, sju tröjor – resa med handbagage (manus-PDF, ChatGPT) | "Tre dagar. Varför packar vi sju tröjor?" | schemalagd 9 jan (v4) | Instagram, TikTok | organisk |
| 038 | 2026-12-25 | Wear | Tvättbråket – dragkamp om byxorna, "är det smutsigt? tvätta" – annars jeansexemplet med Wear (Avraz manus V2, PDF `2026-12-24_RESET-WEAR_Den-ska-i-tvätten_v2.pdf`) | "Den ska i tvätten! Nej, den är ju helt fin." | publicerad 30 dec 12.00 (v5 på Instagram med rabattkod, v3 på TikTok; test) | Instagram, TikTok | organisk |
| 039 | 2026-12-24 | Home | Gästen som stannade – gästerna går, matoset blir kvar i soffan (manus-PDF `2026-12-23_RESET-HOME_Gasten-som-stannade_v1.pdf`, ChatGPT) | "Alla gäster gick. En stannade kvar." | publicerad 29 dec (v2) | Instagram, TikTok | organisk |
| 040 | 2026-12-24 | Wear | Ingen tvättmaskin i rymden – kunskapshook, tröjan som slängs i rymden mot tröjan som hängs tillbaka (manusagenten; v1 byggd 2026-12-26 med Avraz AI-klipp; CD video runda 1: revision till produktion (6/10), v2 byggd 2026-12-26; AI-märks vid publicering) | "I rymden tvättar ingen sina kläder." | publicerad 1 jan (v3) | Instagram, TikTok | organisk |
| 041 | 2026-12-25 | Wear | Kära mormor – brev till en levande mormor som sydde i knappen, varumärkesfilm (Avraz manus V3, PDF `2026-12-25_RESET-WEAR_Kara-mormor_v3.pdf`); v1 byggd 2026-12-28 med Avraz klippförslag (Pexels), lös knapp som effekt, 42 s; CD video runda 1: revision till produktion (5/10) – bl.a. ”Kära” klippt till ”Ära”, text över mun, tre olika kappor; v2 byggd 2026-12-28 med alla punkter åtgärdade (42,7 s, levereras utan ny granskning), i `1 Utkast` `wear_kara-mormor.mp4` (1k21Thql500QwNtYI1ndolOdWXI9gN-rq) | "Kära mormor, du märkte den före mig." | schemalagd 3 jan 12.00 (v2) | Instagram, TikTok | organisk |
| 042 | 2026-12-25 | Wear | Kläder som överlevde civilisationer – Ötzis rock (5 300 år) mot favorittröjan som tappade formen (Avraz idé; v1 byggd 2026-12-27 med Avraz Ötzi-bilder; CD video runda 1: revision till produktion (5/10); v2 byggd 2026-12-27, alla punkter åtgärdade) | "Den här rocken är 5 300 år gammal." | schemalagd 7 jan 20.30 (v2) | Instagram, TikTok | organisk |
| 043 | 2026-12-25 | Move | Hall of Fumes – tävlingen om de mest illaluktande sneakersen sedan 1975, sedan "den svåraste tävlingen är i hallen hos någon annan" (Avraz idé) | "I USA har stinkande skor vunnit pris." | manus | – | – |
| 044 | 2026-12-26 | Move | Hans skor – dottern ringer pappa i gråt, hon tror hon måste lämna Johan, det är hans skor; bara en samtalsskärm (Avraz idé och dialog) | "Pappa…" / "Jag tror jag måste lämna Johan." | väntar på material | – | – |
| 045 | 2026-12-26 | Wear + Move | Detaljen som inte syns – outfitens osynliga detalj, produktduo med grundaren (Avraz manus V1, PDF `2026-12-25_RESET-WEAR-MOVE_Detaljen-som-inte-syns_v1.pdf`); CD video runda 1: revision till produktion (5/10); v2 byggd efter revisionen, i `1 Utkast` `wear-move_detaljen-som-inte-syns.mp4` | "Vad syns aldrig i en outfitvideo?" | utkast (v2) | – | – |
| 046 | 2026-12-28 | Move | Huskurer från 0 till 10 – frysen, tidningspapper, bikarbonat och solen får betyg för hur smidiga de är, tittaren betygsätter Move (idé ur `results/trender/2026-12-28.md`); CD video runda 1: revision (7/10), v2 byggd med alla punkter, v3 med nytt klipp vid "Nu är det din tur" (Avraz) i `2 Organiskt – redo` `move_huskurer-fran-0-till-10_v3.mp4` (1BOIhrgNfp-gPCHq9pW71tKdrG3i_rv99, ersätter v2 1DS4eQ6ZdpMXIdgowFtB0YJvDzKJ35bph); AI-märks | "Huskurer mot luktande skor, från noll till tio." | publicerad 29 dec (v3) | Instagram, TikTok | organisk |
| 047 | 2026-12-28 | Move | Familjechatten – påhittad chatt: skorna i frysen, pappas internettips, mamma tipsar om Move (ChatGPT:s video ombyggd och kortad; v1 egen chattdesign, v2 WhatsApp-stil där mamma först skickar en bild på skorna bredvid köttbullarna) | "Mamma, varför ligger mina skor i frysen?" | schemalagd 5 jan 20.30 (v2) | Instagram, TikTok | organisk |
| 048 | 2026-12-28 | Home | Tjejernas gruppchatt – påhittad chatt i WhatsApp-stil: dejten kommer om 20 minuter, soffan luktar hund, hon hämtar Linas flaska (ChatGPT:s video ombyggd, utan bilder i chatten) | "Tjejer, HJÄLP. Han kommer om 20 minuter." | publicerad 30 dec 20.30 (v1) | Instagram, TikTok | organisk |
| 049 | 2026-12-29 | Home | Soffan söker kärleken – påhittad dejtingapp: soffan svepar nej till doftljuset och tvättmaskinen, matchar med Reset Home (ChatGPT:s video ombyggd) | "Soffan söker kärleken" | publicerad 31 dec (v1) | Instagram, TikTok | organisk |
| 050 | 2026-12-29 | Move | Sökhistoriken – påhittade Google-sökningar som spårar ur: skor i diskmaskinen, sambon, bo hos mamma vid 34, Reset Move (ChatGPT:s video ombyggd) | "hur får man bort lukt ur skor" | schemalagd 12 jan (v1) | Instagram, TikTok | organisk |
| 051 | 2026-12-29 | Home | Svenskbiten – den sista kanelbullen och mormors omtanke, fika → hemmet → HOME (manus-PDF `2026-12-29_RESET-HOME_Svenskbiten_v2.pdf`; utan musik, ingen med rättigheter; v2 efter CD-revisionen, i `1 Utkast` `home_svenskbiten.mp4`, 18iUgeO5s2wcRluoGr9RGRIa6GAtvQEUL) | "En av våra finaste svenska traditioner får plats på ett kakfat." | schemalagd 6 jan 12.00 (v4; korta klipp, flagga i inledningen; `home_svenskbiten_v4.mp4`, 1YukB_Z15bYIoDnJiM-GYI9oNOLbm10-6; AI-märks) | Instagram, TikTok | organisk |
| 052 | 2027-01-02 | Move | Men skorna då? – tröjan tvättas, skorna och gymväskan inte; snabbklippt med kvinnlig röst (beställd i appen Videoflöde; 26 s; CD video runda 1: revision (6/10), v2 byggd med alla punkter, i `1 Utkast` `move_men-skorna-da.mp4`, 1gomMpFtNRjB5zTkLqfekR2ZI3fJnWWfU; v3 med nytt uttal av "Reset Move" (önskemål från appen): `move_men-skorna-da_v3.mp4`, 150997tdhyi60K_jVd-ACQIipoSOELrlq; AI-märks) | "Tröjan tvättar du direkt. Men skorna då?" | utkast (v3) | – | – |
| T01 | 2026-11 | Alla | Molly Sjöwall, 4 sprayer | – | publicerad | Meta | betald |
| T02 | 2026-11 | ? | Ebba Wernlund | – | publicerad | Meta | betald |
| T03 | 2026-11 | ? | Johanna Isacsson | – | publicerad | Meta | betald |
| T04 | 2026-11 | ? | Lara Osman | – | publicerad | Meta | betald |
| T05 | 2026-11 | ? | Sofia Lindström | – | publicerad | Meta | betald |
| T06 | 2026-11-28 | ? | Åsa Wallenrud | – | publicerad | Meta | betald (8 videor: 36fbcced, a7d0609d, a9b51435, 1c1b1bec, 69fc7f50, 438d499f, 7802be92, afaa017c) |
| T07 | 2026-11-15 | ? | Carolina Mårtensson | – | publicerad | Meta | betald (ef6e5193) |
| T08 | 2026-12-01 | ? | Matilda Wik | – | publicerad | Meta | betald (c617a805) |
| E01 | 2026-11 | Wear | Deodorant för kläderna – en produkt | – | publicerad | Meta | betald (Wear "Deodorant för kläderna") |
| E02 | 2026-11 | Paket | Samma som E01 men Kit 3-pack | – | publicerad | Meta | betald (Wear Deodorant – Kit 3-pack) |
| E03 | 2026-11 | Alla | Black week | – | publicerad | Meta | betald (Reset_blackweek) |
| E04 | 2026-12-20 | Night | Sommarminnen – doft och minne (Drive `RESET-NIGHT-Elin-Sommarminnen-v2.mp4`) | "Vet du varför så många förknippar doften av lavendel med lugn och ro?" | publicerad 24 dec (v2) | Instagram, TikTok | organisk |
| E05 | 2026-12-27 | Wear | Fräscha upp – flatlay: plagg för plagg (kavaj, skjorta, halsduk, hoodie, mössa, stickat, jacka, jeans) ”…? Fräscha upp ✓”, ljudet lagt på i plattformarna, filen saknar ljudspår (Avraz egen redigering, manus-PDF `2026-12-26_RESET-WEAR-MOVE-HOME_Frascha-upp-flatlay_v1.pdf`, byggs inte igen; Drive `wear_frascha-upp-flatlay_v3.mp4`, 1JCDi5Lo6rMm99xmL_y1brcyYdAz3fnH4) | "Kavajer?" (inlägg: "Hur fräschar du upp plagg som är svåra att tvätta?") | publicerad 27 dec (v3) | Instagram, TikTok | organisk |
| E06 | 2026-12-26 | Move | Hej mamma – påhittad chatt i WhatsApp-stil: dottern vill lämna Johan, det är hans träningsskor (samma skämt som 044, med mamma och text i stället för pappa och röst). Inte byggd i repot; Drive `RESET_MOVE_Elin-WhatsApp_v5.mp4` (1IC46STGRkxXTLtpAN8aZ-WCVQv1-qBQd, `00 Inkorg`) är 37,8 s, den utlagda 33,0 s, alltså troligen en annan version | "Hej mamma, jag har ett problem…" | publicerad 26 dec | Instagram, TikTok | organisk |
| E07 | 2026-12-28 | Wear | Kappan luktar restaurang – kvinna i garderob berättar och sprayar (Avraz egen utläggning, inte byggd i repot; Drive `kreator-wear-kappan-luktar-restaurang.mp4`, 16r-7QjtKTXvu6lf9907ZMXuA_xFW9k3R, `05 Kläder`) | "Så här slipper du en kappa som luktar restaurang." | publicerad 28 dec | Instagram | organisk |
| E08 | 2026-12-30 | Wear | Animerad förklaring: varför lukten kommer tillbaka och hur zinkricinoleat binder den (Avraz bror, inte byggd i repot, 95 s; Drive 1UHJYLufgRixQbpmGx3cJmUlZmDnwnxGz) | "Din tvättkorg är full av kläder som inte behöver tvättas." | schemalagd 4 jan 12.00 | Instagram, TikTok | organisk |
| E09 | 2026-11-18 | Wear | Vinterplaggen luktar förråd – bildannons, inte 026 (rättat 2026-12-31, Meta visar bara bilder) | "Vintern är här!" | publicerad | Meta | betald (Wear_vinter) |
| E10 | 2026-12-30 | Wear + kit | Unken – animerad lukt som bor i en stickad tröja och vaknar när du blir varm (Avraz bror; Drive `Unken-film-v2.mp4`, 1DSCHxduaBWJtphByfZwDkHm3mB6ng6mw, 60 s). Night-flaskan är grön, ska vara lila | "Schh, jag sover." | utkast | – | – |
| E11 | 2026-12-29 | Wear | Unken väntar på mötet kl. 10 – samma figur, sedan animerad förklaring med zinkricinoleat (Drive `Reset-Wear-Unken-03-59s-9x16.mp4`, 13Dei4-Bsr-d7R6f9vP7vq6IPaidvqcnG, 59 s) | "Schh! Han tror att jag är borta." | utkast | – | – |
| E12 | 2026-12-30 | Wear | Kappan och restaurangen, version 2 av E07 med ny öppning (Avraz bror; Drive `restaurangen_version2.mp4`, 1EOrSxw5s6z_byc06mAhsJOXGY8Jj9I7C, 41 s) | "Sluta kemtvätta kappan efter varje middag ute." | utkast | – | – |
| E13 | 2026-12-21 | Alla | Trybe-reaktioner i rutnät, liknar 032 (Drive `RESET-Trybe-Reaktioner-v4.mp4`, 1io-Ge__zafVqNgFCpqAn0yhyollLJIQS, 27 s) | "Har du också upptäckt RESET?" | utkast | – | – |
| E14 | 2026-12-20 | Night | Kvällsritualen – nästan samma röst som E04, andra bilder (Drive `RESET-NIGHT-Elin-Kvallsritualen.mp4`, 1sfenfan4mzHNyX5E_6xPf5gMf1atgKWH, 60 s). Night-flaskan är grön, ska vara lila | "Vet du varför så många förknippar doften av lavendel med lugn och ro?" | utkast | – | – |

## 2. Resultat och lärdomar

### Lärdomar
Det vi vet nu. Varje punkt säger vilka resultat den bygger på. Lärdomar som gäller alla videor förs in i `brand/regler.md` eller `brand/bank.md`.
- **"Deodorant för kläderna" + en produkt (Wear) + konkreta plagg + tre enkla steg säljer bäst.** Samma video med Kit 3-pack gav nästan samma CPA, på mindre budget. (E01 7 köp, CPA 347 kr; E02 2 köp, CPA 363 kr – 14 nov–4 dec, ur Meta)
- **Hög CTR betyder inte köp.** Molly har högst CTR men dyra köp – bra för räckvidd och nyfikenhet, inte för försäljning. (T01 7,4 % CTR, CPA 1 384 kr – 16–29 nov)
- **Kampanjbudget sprider budgeten ojämnt.** 55 % gick till två Trybe-annonser, de flesta andra fick under 100 exponeringar – för lite data för att utse vinnare bland våra egna. Våra nya videor har knappt fått budget. (13–19 och 16–29 nov) → Testa med lika budget per annons (ABO).
- **Publiken är äldre än vi trott.** 84 % av spend gick till 45+ (55–64 35 %, 45–54 32 %, 65+ 17 %). → Testa videor för 45–65 (tradition, fina plagg, hemmet). (13–19 nov)
- **CPM är mycket hög** (ca 500–780 kr, normalt 60–150) → bredda målgruppen. (båda perioderna)
- **Kassan blev bättre:** 9 % av kundvagnarna blev köp 13–19 nov, 44 % 16–29 nov.
- **Ungefär hälften av länkklicken når inte landningssidan** → kolla laddtiden i mobilen. (16–29 nov: 330 klick → 168 visningar)

**Organiskt** (Buffer, hämtat 27 dec; få inlägg, så det är riktningar och inte bevis):
- **TikTok-visningarna säger inget om videon.** De flesta inläggen sedan slutet av oktober ligger på 660–890 oavsett innehåll (enstaka på 200–300; median 790). Jämför tittartid. (35 inlägg före 21 dec, 5 videor sedan dess)
- **På Instagram följs visningar och tittartid åt.** De tre med över 10 s snittid fick 894–2 608 visningar (031, 018, en Move-video 13 nov utan annons-id); resten högst 327, median före 21 dec 59. Vad som orsakar vad vet vi inte.
- **Mormor/tradition med ett konkret knep håller kvar längst bland videorna med annons-id**, i två perioder: 031 (23 dec) 14,6 s Instagram och 5,8 s TikTok, 018 (6 nov) 11,7 och 8,6 s. På Instagram är de de två högsta av alla inlägg; på TikTok har äldre, oidentifierade inlägg nått 9,7 s. De fick också sparningar (6 och 3). Sannolikt skäl: hooken säger något oväntat mot tittarens vana ("tvättade aldrig", "snötvätt") och lovar något att använda. Jämför 034 (samma produkt, problemfråga) 5,7 och 3,5 s. Osäkert: annan dag och tid, helgdagar för 034, 033 och E04, två videor. → Prioritera vinkeln (`bank.md`).
- **Längden var inte hindret:** 031 är 38 s och 018 30 s, och andel sedd på Instagram var ca 38 % mot 22 % för 034 (26 s) och 28 % för 033 (23 s).
- **Inga delningar** på någon video sedan 21 dec (5 videor, 2 plattformar). För få visningar för att döma delningsraderna.
- **Tidpunkten förklarar inte skillnaderna** så här långt: TikTok är jämn, och Instagrams bästa gick ut kl. 12.00 en onsdag, 20.34 en fredag och 11.20 en fredag.
- **Ännu för tidigt:** 033 (tyst montage) var ett dygn gammal. E06 (chatten "Hej mamma", 26 dec) håller 3,9 s på TikTok och 8,8 s på Instagram efter två dygn, 7 gillningar på TikTok mot 0–2 för de andra i veckan: lovande för skämtet i 044, men små tal.

### Iakttagelser (Creative Director)
Enstaka fynd från granskningar. Ett fynd blir regel när det setts i minst tre annonser eller i resultat från två perioder (`.claude/agents/creative-director.md`).

| Iakttagelse | Annonser | Status |
|---|---|---|
| Manuset kräver material som inte finns (samma man i flera scener, ålder, plagg, hela inledningen i rymden, samma soffa i alla scener) | 036, 039, 040, 041, 042 | delvis åtgärdat med *måste/gärna* (§4). **Ingen regel (Avraz, 2026-12-24):** manusförfattaren får tills vidare skriva oberoende av material |
| Röstens första ljud klipps bort när första röstbiten börjar för sent; syns bara med tal-till-text på den färdiga videon | 041 | 1 av 3 |
| Delningsraden ger lite skäl att skicka (går inte att förstå direkt, eller pekar inte ut någon) | 040, 045, 046 (rättad i manuset) | 3 av 3 |
| Omslag i Buffer: Avraz valde människor och resultat i stället för hookrutan (036, 032). Ett val, inget bevis och ingen regel (Avraz, 2026-12-22) – vilket omslag som är bäst vet vi inte. Ändra inte omslag Avraz har valt | 032, 036 | blir regel bara om resultat visar det |
| Avraz ratar AI-bilder som syns vara AI (person som pratar till kameran utan att höras, plagg som åker på som av sig självt) och scener som ser billiga ut (spray mot plagg i badrum) | 037 | 1 av 3 (Avraz feedback 2026-12-23) |
| Löftet om lösningen kommer först efter 5 s (regel 3): 038 ca 7 s, 052 manus ca 11 s | 038, 052 | 2 av 3 |
| Inläggstextens första rad avslöjar vändningen som videon bygger sin förväntan på | 044 | 1 av 3 |
| Manuset säger mer än källan stödjer (soporna som brinner upp utan källa; presens om en tävling senast belagd 2018) | 040, 043 | 2 av 3 |
| Inläggstexten har fler än fem hashtags | 043 | 1 av 3 |
| Plagget som ska visa problemet ser nytt och omtyckt ut (stockmodell som poserar eller gosar), så problemet syns inte | 042 | 1 av 3 |
| Slutbildens flaska är beskuren i överkanten (pump eller kork) | 039, 040, 046 (rättad i v2) | 3 av 3 |
| Personer i stockklipp ska kännas som målgruppen och bära vardagskläder (Avraz bytte ett klipp med traditionella kläder) | 046 | 1 av 3 |
| "Reset" utan produktnamn efter sig ("Kommentera Reset, …") uttalades "Räsett" av Evelina. Tal-till-text hör det inte. Skrivet `Ree-set` eller `Ri-sett` blev vokalen rätt; mät vokalen (praat-parselmouth, F1 under ca 500 Hz) mot ett rätt "Reset" | 038 v4 | 1 av 3 (Avraz hörde det) |
| De två starkaste organiska videorna är 30–38 s, längre än "7–30 s" (`regler.md` §4) | 018, 031 | 2 av 3 |
| Tyst montage utan röst: kort tittartid (1,9 s TikTok, ett dygn gammal) | 033 | 1 av 3 |
| Lång frågehook ("Vet du varför så många förknippar …"): kort tittartid (2,3 s TikTok) | E04 | 1 av 3 |
| Inklistrad effekt (objekt lagt i filmklipp) syns: kantigt snitt, ingen kontaktskugga | 051 | 1 av 3 |
| Liggande klipp på suddiga band i stället för helbild | 051 | 1 av 3 |
| Klipp helt ur fokus valt för en känslobild (syns först i helskärm, inte på litet kontaktark) | 051 | 1 av 3 |
| Manus som bygger på musik, men vi har ingen musik med rättigheter | 051 | 1 av 3 |
| Slutbildens packshot (`ai-move-rosa-staende.jpg`) har en silverplomb som ser ut att spräcka etiketten | 052 | 1 av 3 |
| Personerna i stockklippen syns redan i en annan annons (mormor och barnbarn i 041 och 051); Avraz vill ha nya | 051 | 1 av 3 (Avraz feedback 2026-12-29) |
| AI-genererade klipp (Gemini) där föremål försvinner mitt i klippet; kontrollera med fyra bilder i sekunden före bygge | 051 v3 | 1 av 3 (Avraz feedback 2026-12-29) |

**Nästa test:** ABO, lika budget per annons (~50 kr/dag i 3–4 dagar, ~1 000 exponeringar var): E01, T01, 018, 026, 019, 027. Bredare målgrupp.

### Betalda resultat (Meta)
En rad per annons och period. Rådata i `results/meta/`. Hook rate och ROAS saknas i exporterna – ta med *3-sekunders videovisningar* och *köpvärde* i nästa export.

| ID | Period | Spenderat (kr) | Exponeringar | Hook rate | CTR | Kundvagn | Köp | CPA (kr) | ROAS |
|---|---|---|---|---|---|---|---|---|---|
| T01 | 13–19 nov | 819 | 1 311 | – | 4,1 % | 8 | 0 | – | – |
| T02 | 13–19 nov | 596 | 1 048 | – | 2,3 % | – | 0 | – | – |
| T03 | 13–19 nov | 185 | 355 | – | 1,7 % | – | 0 | – | – |
| E01 | 13–19 nov | 178 | 319 | – | 4,4 % | 3 | 0 | – | – |
| T04 | 13–19 nov | 74 | 137 | – | 2,9 % | – | 0 | – | – |
| 018 v3 | 13–19 nov | 59 | 116 | – | 3,4 % | – | 0 | – | – |
| T05 | 13–19 nov | 59 | 88 | – | 1,1 % | – | 0 | – | – |
| 013 | 13–19 nov | 42 | 118 | – | 1,7 % | – | 0 | – | – |
| 019 | 13–19 nov | 39 | 64 | – | 3,1 % | – | 0 | – | – |
| E09 | 13–19 nov | 15 | 26 | – | – | – | 0 | – | – |
| 022 v6 | 13–19 nov | 8 | 21 | – | 4,8 % | – | **1** | 8 | – |
| **Totalt** | 13–19 nov | 2 587 | | | | 11 | 1 | | |
| E01 | 16–29 nov | 2 365 | 5 104 | – | 2,2 % | 13 | **7** | **338** | – |
| T01 | 16–29 nov | 1 384 | 1 869 | – | 7,4 % | 10 | 1 | 1 384 | – |
| T02 | 16–29 nov | 540 | 860 | – | 2,1 % | – | 0 | – | – |
| 018 v3 | 16–29 nov | 473 | 794 | – | 2,5 % | 1 | 1 | 473 | – |
| E02 | 16–29 nov | 425 | 868 | – | 1,8 % | – | 0 | – | – |
| E03 | 16–29 nov | 109 | 184 | – | 2,2 % | – | 0 | – | – |
| 019 | 16–29 nov | 72 | 127 | – | 2,4 % | – | 0 | – | – |
| T06 | 16–29 nov | 45 | 82 | – | 1,2 % | 1 | 1 | 45 | – |
| E09 | 16–29 nov | 15 | 26 | – | – | – | – | – | – |
| 022 v6 | 16–29 nov | 6 | 15 | – | 6,7 % | – | 1 | 6 | – |
| **Totalt** | 16–29 nov | 5 901 | | | | 25 | 11 | 536 | |
| E01 | 14 nov–4 dec | 2 429 | 5 272 | – | 2,3 % | 15 | **7** | **347** | 1,24 |
| T01 | 14 nov–4 dec | 1 529 | 2 210 | – | 7,0 % | 10 | 1 | 1 529 | 0,36 |
| E02 | 14 nov–4 dec | 725 | 1 786 | – | 1,6 % | 3 | 2 | 363 | 1,38 |
| T02 | 14 nov–4 dec | 596 | 1 048 | – | 2,3 % | – | 0 | – | – |
| 018 v3 | 14 nov–4 dec | 499 | 841 | – | 2,0 % | 1 | 1 | 499 | 0,56 |
| T06 (7802be92, afaa017c) | 14 nov–4 dec | 103 | 188 | – | 2,1 % | 3 | 2 | 51 | 6,58 |
| **Totalt, alla 32** | 14 nov–4 dec | 7 079 | 13 756 | | | 32 | 14 | 506 | 0,86 |

Perioden 14 nov–4 dec är hela kampanjen, läst direkt ur Meta 2026-12-31 (köp kan ha räknats till i efterhand); de äldre raderna ingår i den. 23 av 32 annonser fick under 100 kr och går inte att bedöma. CTR = utgående klick.

Perioderna överlappar (16–19 nov finns i båda). Övriga annonser (bilder, linnespray m.fl.) fick under 45 kr var och är inte med.

### Organiska resultat (TikTok, Reels)
| ID | Plattform | Datum | Visningar | Tittartid | Delningar | Sparningar | Kommentar |
|---|---|---|---|---|---|---|---|
| 031 | Instagram | 23 dec | 2608 | 14,6 s | 0 | 6 |  |
| 031 | TikTok | 23 dec | 783 | 5,8 s | 0 | – |  |
| E04 | Instagram | 24 dec | 53 | 4,8 s | 0 | 0 |  |
| E04 | TikTok | 24 dec | 791 | 2,3 s | 0 | – |  |
| 034 | Instagram | 25 dec | 327 | 5,7 s | 0 | 0 |  |
| 034 | TikTok | 25 dec | 824 | 3,5 s | 0 | – |  |
| 033 v3 | Instagram | 26 dec | 157 | 6,6 s | 0 | 0 | ca ett dygn gammal |
| 033 v3 | TikTok | 26 dec | 784 | 1,9 s | 0 | – | ca ett dygn gammal |
| 018 | Instagram | 6 nov | 894 | 11,7 s | 1 | 3 | |
| 018 | TikTok | 6 nov | 837 | 8,6 s | 0 | – | |
| E05 | Instagram | 27 dec | 122 | 2,6 s | 0 | 0 | bara ett par timmar gammal vid hämtningen |
| E06 | TikTok | 26 dec | 806 | 3,9 s | 0 | – | hämtat 28 dec, 7 gillningar |
| E06 | Instagram | 26 dec | 158 | 8,8 s | 0 | 0 | hämtat 28 dec |

Hämtat ur Buffer 27 dec. Äldre inlägg (före 21 dec, utan annons-id): Instagram 41 st, median 59 visningar (högst 1 038); TikTok 35 st, median 790 (högst 891).
