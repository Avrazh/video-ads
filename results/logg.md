# RESET – logg: annonsregister, resultat och lärdomar

Det gemensamma minnet mellan sessioner. Läs **Pågående** och **Annonsregistret** i början av varje session. Uppdatera när något blir klart, levereras eller testas.
Senast uppdaterad 2026-12-26.

## Pågående och öppna uppgifter
- **Till dagliga uppgiften 27 dec – bygg 042** (Kläder som överlevde civilisationer, i `Godkända för produktion`) före 041 (Avraz, 2026-12-26: "den kan byggas imorgon bitti som vanligt"). Avraz vill att hans Ötzi-bilder används ("mina ötzi bilder blir bra", efter att ha fått veta att museibilder kan kräva licens) – det ersätter manusets regel om enbart tecknad rock. Märk rekonstruktionen litet "Rekonstruktion". Material i `00 Inkorg`: `ötzi coat.jpg` (1QOhuBZOo9n9korBwctc4LaMygrNxojdP), `ötzi the iceman.jpg` (1JgrVJ49n2IAgSERtmgHeL07hh0D-uL6a), `190816-Iceman-body-01.jpg` (12gbvWocLo33A9547wWIlbSkkoq28eo-W), pyramider `14799858_…` (1UJOjEh6x9VTNgh7Eko-XAvPhNKm9kiwh, förstahandsval) och `19502488-…` (1YEdX1hQF5PImI9ZlsQV4qji_hMq6cjsY). Is, uttänjd tröja och tröja i tvättmaskin: biblioteket, sedan Pexels. Ta bort raden när videon är byggd.
- **Ny klippbank från Avraz (2026-12-25):** 46 klipp WEAR och MOVE i Drive `Spray in action/2026-12-25 – …`, listade i `assets/KATALOG.md` (`grep 20261225`). Prioritera dem i nästa Wear- och Move-produktioner: nya, samma miljö, grundarens ansikte finns. Ger nya Wear-jeansklipp (004, 005, 008) i stället för det ofta använda `avraz-wear-sprayar-jeans-motljus.mp4`. Förslag (verktyg): `tools/materialsok.py` visar bara filer som finns lokalt, så klippen syns inte där förrän de importerats.
- **Buffer-kö, godkänd av Avraz 2026-12-24** (i chatten: en om dagen, lägg in så fort en plats blir ledig; 10 platser, var video tar två). Videorna är granskade och uppladdade till Buffer. Instagram `6b2ae71901be4a856cb995b6` (reel, `shouldShareToFeed`), TikTok `6b2ae76c01be4a856cb9a0e9` (`isBrandOrganic`); `customScheduled`, `automatic`. Kolla med `list_posts` först så inget läggs dubbelt. Ta bort raden när den är inlagd och sätt *schemalagd* i registret.
  - **037** tors 31 dec 11.00 · asset `6b2d0acfa8521f015f9b55d4` · omslag 2400 ms · AI-märkt · text: "Tre dagar. Varför packar vi sju tröjor? 🧳⏎Reset Wear tar bort dålig lukt och fräschar upp. Spraya, låt lufttorka, och tvätta det som är smutsigt.⏎⏎Skicka till din reskompis som alltid packar för mycket 👇⏎Länk i bion 👆⏎⏎#resetlabs #packning #resa #tvättamindre" + TikTok `#svensktiktok`, Instagram `#klädvård`
- **Manus från Avraz** (sett 25 dec): `2026-12-24_RESET-NIGHT_Hotell-i-kvall_v2.pdf` ligger i `Manus`, inte godkänt. `2026-12-24_RESET-WEAR_Den-ska-i-tvätten_v2.pdf` (038 V2) är godkänt och byggt, se nedan.
- **045 – Creative Director, video runda 1** (2026-12-26): **revision, till produktion** (`v2/`, levereras utan ny granskning). 5/10. Tre krav: nya klipp 16,9–19,9 (006 och 039 ur klippbanken), närmare beskärning i hooken, mörk remsa 6,2–7,2. Fråga till Avraz: vid "låt lufttorka" sprayar han fortfarande – 052 ca 3,0–4,2 s visar upphängningen; byts bara om han säger ja. Detaljer i annonsens README. **Avgjort (Avraz, 2026-12-26): lufttorkningen lämnas som den är.** (Kontrollerat: flaskan är sänkt under raden, och 052 innehåller ingen upphängning.)
- **Manus som väntar i `Manus`** (26 dec): åtta obyggda, inget godkänt. Därför skrevs inget nytt manus 26 dec.
- **044 manus** (Hans skor, Move, Avraz idé och dialog): godkänt av Creative Director 2026-12-26, runda 1, 7/10 på gränsen. Väntar på Avraz (PDF:en byggs om och läggs i `Manus`). Gärna-förslag i README:n, bland annat att inläggstexten inte ska avslöja skorna. Avraz spelar in replikerna själv. Banken uppdaterad (problem, format, hook, delning).
- **043 manus** (Hall of Fumes, Move, Avraz idé): godkänt av Creative Director 2026-12-25, runda 2, 7/10 på gränsen (runda 1: revision, tempus och "Dina skor tävlar"). Väntar på Avraz (PDF:en byggs om och läggs i `Manus`). Pris och sko till hooken saknas som material. Före publicering: högst fem hashtags.
- **042 manus** (Kläder som överlevde civilisationer, Wear, Avraz idé): godkänt av Creative Director 2026-12-25, runda 1, 7/10 på gränsen. Väntar på Avraz (PDF till `Manus`). Gärna-förslag i README:n, bland annat en tydligare rad om vanan.
- **Färdiga videor sparas inte längre i git** (Avraz, 2026-12-24, `CLAUDE.md`, *Arbetsflöde*). Gamla ligger kvar. Inga kopior av gamla videor laddas upp till Drive (Avraz). `render.sh` har låst Hyperframes-version och normaliserar ljudet; 037 v4 provbyggdes om från en ren kopia.
- **Schemalagt i Buffer** (2026-12-22, svensk tid, Instagram och TikTok; så görs det: `creative-director.md` §5): 031 ons 23 dec 12.00 · E04 tors 24 dec 21.00 · 034 fre 25 dec 11.00 · 033 v3 lör 26 dec 11.00 · 032 v2 sön 27 dec 15.00 · 036 v3 mån 28 dec 20.30. Första gången via Buffer – 031 och E04 har gått ut (kontrollerat 25 dec). 035 v1 inlagd 26 dec: ons 30 dec 20.30 (Buffer full igen, 10/10; 037 läggs in när 033 gått ut, sedan 038 v3 – inte intill 035). 039 inlagd 25 dec: tis 29 dec 12.00; Buffer är då full (10/10), två platser blir lediga när 034 gått ut 25 dec 11.00 → 035 läggs in vid nästa körning. **E04** säger "spara nästan 45 %" om 4-packet: stämmer (549 kr, Avraz 2026-12-22). 034 gick ut 25 dec och är flyttad till `PUBLICERADE`. 038 v3 ligger i `Redo att publicera` (sett 25 dec kväll), inte schemalagd än.
- **037 – Creative Director, video runda 1** (2026-12-23): **revision, till produktion** (`v2/`, levereras utan ny granskning). 6/10. Tre krav, alla löses med andra sekunder ur `ai-wear-kvinna-luktar-troja-visar-flaskan` (produktintroduktionen, sprayningen, leendet på "fräschar upp"). Rösten är rätt: stable-ts `small`/`medium` hörde "lufttolka", `turbo` hör "lufttorka" – använd `turbo` när ett ord verkar fel. Detaljer i annonsens README.
- **037 utkast (v2) klart** (produktionen 2026-12-23, efter CD runda 1): alla tre krav och de tre gärna-punkterna åtgärdade (reskompisarna utan resväska). 26,2 s, −14,5 LUFS, eget betyg 6/10. Drive UTKAST: `wear_tre-dagar-sju-trojor.mp4` (1KohirfPyttoOEeZPECaI6nQfJlH87_cE). Granskas inte igen.
- **037 utkast (v3) klart** (2026-12-23, efter Avraz feedback): prat i bild borttaget, ny sprayscen och lufttorkning, AI-påtagandet av tröjan bortklippt, flagga vid "Gjord i Sverige", resväskor i stället för damerna. 26,2 s, −14,5 LUFS. Drive UTKAST: `wear_tre-dagar-sju-trojor_v3.mp4` (15ZYTsgmf6m72Jieu_z8lmsvSCvsfG15W).
- **037 utkast (v4) klart** (2026-12-24, Avraz ja till förslaget): bara skarpare bild, röst, texter och tider som v3. Tvättscenen bytt till 4K-klipp (tydligt bättre); AI-klippen marginellt skarpare (Real-ESRGAN, ansikten original); flaskscenen 10,8–13,7 oförändrad (modellen förvanskade ansikte och etikett). Drive UTKAST: `wear_tre-dagar-sju-trojor_v4.mp4` (1apsZFlVypJGRdVz5wuvjIgX0_ybDCdII).
- Förslag (produktion, 037 v4): Real-ESRGAN ger lite på mjuka AI-klipp och förvanskar etiketter och ansikten; be om AI-klipp i riktig 1080p när de genereras i stället för att rädda dem efteråt.
- Förslag (produktion, 039): HOME-flaskan är 200 ml enligt Avraz produktfoton och etiketten, men produkttabellen i `CLAUDE.md` säger 100 ml – Avraz bör bekräfta. Manus-PDF:en kallar HOME-etiketten "mintgrön", men den är lila. `ai-home-soffa.jpg` har förvanskad etikettext och `ai-home-hand-sprayar-soffkudde.mp4` fel flaska – använd inte som HOME-produktbild.
- **038 utkast (v2)** – Creative Director video runda 1 (2026-12-25): **godkänt för Avraz, 6/10**, ingen revision (tre gärna-punkter i README:n). Drive UTKAST: `wear_den-ska-i-tvatten.mp4` (10UF9z73Y7rTEmqwy0IC5rbjA6USCXiXf). Jeansklippet är även med i 035 (väntar på Buffer) – lägg inte ut dem samma vecka. V1-manuset byggs inte. Nya regler i `regler.md` §4 ur iakttagelser: ansikte i hooken när det finns, och läsbara rader på slutbilden.
- **038 utkast (v3) klart** (2026-12-25, Avraz): ny jeansdemo ur klippbanken (004, 005, 007, 008), grundarens ansikte och WEAR läsbart; inte längre samma jeansklipp som 035. 21,7 s, eget betyg 6/10. Drive UTKAST: `wear_den-ska-i-tvatten_v3.mp4` (19Q0PRulglUiE6eUzsXHfdShMplmPrnr8). Ingen ny CD-granskning.
- **039 – Creative Director, video runda 1** (2026-12-24): **revision, till produktion** (`v2/`, levereras utan ny granskning). 5/10. Tre krav, inget nytt material: samma soffa genom hela videon (4,0–5,7 och 15,8–16,9), sprayklippet i stället för stillbilden 13,4–15,8, och dörren som stängs i hooken. Detaljer i annonsens README.
- **039 utkast (v2) klart** (2026-12-24): alla tre krav och båda gärna-punkterna åtgärdade, ingen ny granskning. Drive UTKAST: `home_gasten-som-stannade.mp4` (1_ncFOgWGZmw1WyWAxINn10HrufCXU6IY). Vid publicering: inläggstexten med "tagga någon" står i annonsens README.
- **040 – Creative Director, video runda 1** (2026-12-26): **revision, till produktion** (`v2/`, levereras utan ny granskning). 6/10. Två krav, båda går att lösa utan Avraz i första hand: "sen slängs den" måste visa att tröjan slängs, och samma beige tröja genom demon 12,2–18,9 (AI-kvinnans klipp). v1 är inte uppladdad. Detaljer i annonsens README.
- **040 utkast (v2) klart** (2026-12-26): båda kraven och gärna 3 åtgärdade, gärna 4 går inte (inget klipp). Kastet vid "slängs" är byggt ur AI-klippet (inget Pexels-klipp dög). Ingen ny granskning. `ads/040-tvatten-i-rymden/v2/reset-040-v2.mp4`, laddas upp av den som startade produktionen. Drive UTKAST: `wear_tvattmaskin-i-rymden.mp4` (1IslWYPAQTNZpi8cDPTtrCCxPy75QsvkP).
- **040 utkast (v3) klart** (2026-12-26, Avraz): kastet borttaget, i övrigt som v2. Drive UTKAST: `wear_tvattmaskin-i-rymden_v3.mp4` (1dAExlL2YUdbCS1X2vQsdaYZAKn225Dkw). Ingen ny CD-granskning.
- **Tider, första siffrorna ur Buffer** (27 okt–20 dec, få inlägg): Instagram-videor fick oftast under 200 visningar, men 1 204 sön 15.01, 1 036 fre 20.34 och 894 fre 11.20. TikTok ligger runt 800 oavsett tid.
- **Materialval** (2026-12-22, `regler.md` §4 *Det bästa som finns*): produktionen bygger med bästa tillgängliga klipp (exakt → samma handling med annan person/plagg → samma känsla) och stannar bara om inget rimligt finns. Ny sökning `tools/materialsok.py` med synonymer och kontaktark. Orsak: i 036 fanns A och B redan i biblioteket men ratades som fel person/plagg.
- **Röstbanken** (2026-12-22, `regler.md` §6): sex svenska röster (Peter, Magnus, Max, Evelina, Malin, Elin). Manusförfattaren väljer röst per manus och varierar. Robert och Elias borttagna – de uttalade "Reset" fel. Prov i Drive `12 Röster` (`röstprov-<namn>.mp3`).
- **Daglig uppgift** (schemalagd uppgift `trig_012y5c3xHS4RDFNx3AxmmaNS`, Sonnet 5.6, varje dag kl. 08.00; ändrad 2026-12-22). Modeller (Avraz, 2026-12-22, för kostnaden): `produktion` kör alltid Sonnet 5.6 (står i agentfilen); `manusforfattare` och `creative-director` ärver modellen från den som startar dem. (1) Status från `PUBLICERADE`. (2) `produktion` bygger ett godkänt manus från `Manus/Godkända för produktion`. (3) `manusforfattare` skriver ett nytt Wear-manus. Manus granskas av `creative-director` före leverans – högst två revisionsrundor, sedan till Avraz. Video granskas en gång – vid revision levereras v2 utan ny granskning. (4) Söndagar (Avraz, 2026-12-24; förut måndagar): CD:s veckogenomgång av resultat, iakttagelser, regler och bank, sedan städningen. Rutinens instruktion måste säga ”Söndagar” (bara Avraz kan ändra den). Slår ihop sin PR; bara CD ändrar `regler.md` och `bank.md`, ingen ändrar `CLAUDE.md`, `.claude/` eller `tools/`.
- **Creative Director** (agent `creative-director`, skapad 2026-12-22, testad på 036): fyra ansvar – manusgranskning, videogranskning, resultatanalys och kunskapsförvaltning (håller de fyra filerna korta och aktuella; Avraz generella feedback förs in direkt i reglerna, specifik feedback blir en ny version). Max två revisionsrundor för manus, en granskning för video.
- **Agenten `produktion` skapad 2026-12-22** och testad samma dag på 036 (se nedan): godkänt manus → röst, material (varierat med `tools/materialanvandning.py`), bygge, granskning → videoutkast. Efter testet fick den verktyget WebSearch, så att den kan söka på Pexels (förslaget kom från agenten). Bygget testat på 036 samma dag.
- **036 utkast (v1) klart** (produktionsagenten 2026-12-22): byggt med Avraz klipp A, B, D, E (C behövdes inte – löst med slutet av A). 30,8 s, betyg 6/10, på Drive `UTKAST – dagliga Wear` (`wear_varfor-tvattar-jag-ens.mp4`, 1QQF6sQeY7ii9orzTwR-Syk9uOQogrhn5). Väntar på Avraz godkännande. Förbättringar: hook med ansikte (mannen luktar på kavajen och tittar in i kameran), middag 45–65 med levande ljus i stället för det unga paret, smutsiga kläder i E.
- **036 – Creative Director, video runda 1** (2026-12-22): **revision, till produktion** (`v2/`). Betyg 6/10 (belöning 6 · förväntan 7 · hook 5 · delbarhet 6). Förbuden, texten och ljudet (−14,8 LUFS) OK, men bild mot röst brister: "I kväll på middagen" (19,3–22,2 s) visar ett ungt par utomhus. Övrigt: ansikte i hooken (förslag `avraz-wear-luktar-pa-brun-rock.mp4` 1,8–3,7 s), leendet direkt på "fräschar upp", tydlig flaska i slutbilden. Detaljer i `ads/036-varfor-tvattar-jag-ens/README.md`. Runda 2 av högst 2 återstår. v1 ligger kvar i UTKAST.
- **036 utkast (v2) klart** (produktionen 2026-12-22, efter CD runda 1): alla fyra kravpunkter åtgärdade – middagen är nu ett par vid dukat bord med levande ljus (Pexels 6270174, nivå 2: paret är runt 30, partnern syns inte), ansikte i hooken från 1,8 s (`avraz-wear-luktar-pa-brun-rock.mp4`, 5:e användningen), leendet direkt på "fräschar upp", ny slutbild med tydlig flaska (`ai-wear-flaska-pa-marinbla.jpg`) och större garantirad. Gärna-punkten (studioställningen) inte åtgärdad – inget hemmaklipp utan flaska. 30,8 s, −14,8 LUFS, eget betyg 6/10 (hook 5 → 6). Drive `UTKAST – dagliga Wear`: `wear_varfor-tvattar-jag-ens_v2.mp4` (1HaJIAs7z0QNG_zqmsfN5QWEsEDvOatQW). Granskas inte igen. Bättre material vore D-prompten (par 55+ vid middag, ulltröja).
- **036 utkast (v3) klart** (produktionen 2026-12-22, Avraz feedback): ny middag med stickad tröja, "Tagga någon" med gänget och mobilen, text och klipp byts på samma ruta. 30,7 s, −14,8 LUFS, eget betyg 6/10. Drive UTKAST: `wear_varfor-tvattar-jag-ens_v3.mp4` (1x2MHnVhZD33yp4kznye3VjSCAeAL_TSi). Förslag: låt texterna i `make.py` starta en halv bildruta tidigare (`half()` i 036 v3), annars ligger gammal text kvar en ruta in i nästa klipp.
- **Förslag (produktionsagenten):** (1) Hyperframes höjde ljudet från −16 till −13,3 LUFS i 036 – mät alltid den färdiga filen och normalisera efteråt (`ffmpeg -c:v copy -af loudnorm=I=-15`), eller sänk `loudnorm` i make.py till ca −18. (2) Kolla `md5sum` mot `assets/video/footage/` innan ett klipp från Drive importeras – A till 036 fanns redan under ett annat namn. (3) Agenten `produktion` är nu testad hela vägen (röst → material → bygge → Drive).
- **Drive `12 Röster`:** rösten till 036 laddades upp två gånger av misstag. Dubbletten heter `DUBBLETT-radera-reset-036-v1-peter-v4.mp3` (1i779S6EFG58UfBUBrsseVMfih17xkRZu) – radera den i Drive.
- **Agenten `manusforfattare` testad 2026-12-22** (PR #159). Testmanuset (Wear, "Deo varje morgon") togs bort på Avraz begäran. Nytt Wear-manus: 036 "Varför tvättar jag ens den här?" (godkänt 2026-12-22). Ändrat efter testet: ingen röst före Avraz godkännande och inget materialsök i manussteget (`regler.md` §6, agentfilen, `/manus`, `/bygg`).
- **stable-ts saknades i miljön** (2026-12-22). Startskriptet installerade torch med CUDA (3–4 GB) och den raden gick inte igenom. Lagat: torch installeras nu som CPU-version från download.pytorch.org (tillåten i miljön), med ett nytt försök och en varning. Testat i en ren venv med tal-till-text på en ElevenLabs-fras. Kontrollera i nästa nya session att `import stable_whisper` fungerar.
- **033 v4:** visa en riktig gymväska när rösten säger "gymväskan" (Carolina 4–6 s, eller Pexels: duffle bag/sports bag). Gör "Svett" och "Låt torka" tydligare.
- **034:** saknar en riktig kavaj vid julbordet och en tydlig luktgrimas (för en eventuell v2). OpenArt: "Man i mörk kavaj sitter vid dukat julbord med ljus, luktar på kavajärmen och grimaserar lätt, 9:16, lugn kamera, ingen text." Rösten är kontrollerad med tal-till-text 2026-12-22 – orden stämmer.
- 031: ett riktigt klipp där någon borstar kläder. · 030: AI-bild på loppor.
- Manus som inte är byggda: "Va? Finns det en spray för luktande skor?" och Trybe V16 "Hemmets lukt". · 023 grundarvideon.
- Hundmanuset med Jenna ska spelas in igen med Elise (måste läggas till från röstbiblioteket).
- Fyll i registret: status, plattform och distribution för de annonser där det står "?".
- Spara COSMOS-intyget för Polyfix (Krahn) och Polyfix tekniska datablad.
- Avas mejl från 11 december.

## 1. Annonsregister
En rad per annons. Ny annons eller version → uppdatera raden. Detaljer i `ads/NNN-…/README.md`.
**ID:** `001`–`999` = våra egna (i `ads/`) · `T01…` = Trybe-kreatörer · `E01…` = andra annonser (inte byggda i repot).
**Status:** manus · väntar på material · utkast · schemalagd · publicerad · pausad. Godkännande sker i Drive (`CLAUDE.md`, *Godkännande och feedback*): manus-PDF i `Godkända för produktion`, video i `PUBLICERADE`. **Distribution:** organisk · betald (Meta-namn inom parentes) · ? = inte känt.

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
| 026 | 2026-11-16 | Wear | Plaggen ingen tvättar | "Här är plaggen nästan ingen tvättar." | klar (v1) | Meta | betald (Wear_vinter) |
| 027 | 2026-11-30 | Wear | Sovande lukt | Luktar på ärmen: "Den luktade ju inte i morse." | klar (v2) | Meta | betald (knappt budget) |
| 028 | 2026-12-16 | Wear | Köpannons: kappan i tio år (Trybe V12/V02) | "Samma kappa. I tio år." | klar (v4) | ? | ? |
| 029 | 2026-12-19 | Wear | Vinted – second hand-lukten (Trybe V01) | Drömfyndet luktar någon annans garderob | klar (v2) | ? | ? |
| 030 | 2026-12-19 | Wear | Kunskapshook: loppis kommer från loppor | "Loppis kommer från ordet loppor. Men varför?" | klar (v3) | ? | ? |
| 031 | 2026-12-20 | Wear | Mormors tre knep | "Mormor tvättade aldrig sin vinterkappa." | publicerad 23 dec (v1) | Instagram, TikTok | organisk |
| 032 | 2026-12-21 | Alla | Supercut av Trybe-kreatörer | v2: "Jag tänkte att jag skulle lura min sambo." | schemalagd 27 dec (v2) | Instagram, TikTok | organisk |
| 033 | 2026-12-21 | Move | Tyst montage för löpare | "Lukta aldrig på dina löparskor." | schemalagd 26 dec (v3), v4 öppen | Instagram, TikTok | organisk |
| 034 | 2026-12-21 | Wear | Julbordet i kavajen (daglig) | "Varför luktar kavajen julbord dagen efter?" | publicerad 25 dec (v1) | Instagram, TikTok | organisk |
| 035 | 2026-12-22 | Wear | Erkännandet – vi sniffar alla på kläderna (daglig) | "Du sniffar på kläderna innan du tar på dig dem. Vi vet." | schemalagd 30 dec (v1) | Instagram, TikTok | organisk |
| 036 | 2026-12-22 | Wear | Varför tvättar jag ens den här? – ulltröjan vid maskinen, tre steg (manusagenten) | "Varför tvättar jag ens den här?" | schemalagd 28 dec (v3) | Instagram, TikTok | organisk |
| 037 | 2026-12-23 | Wear | Tre dagar, sju tröjor – resa med handbagage (manus-PDF, ChatGPT) | "Tre dagar. Varför packar vi sju tröjor?" | utkast (v4) | – | – |
| 038 | 2026-12-25 | Wear | Tvättbråket – dragkamp om byxorna, "är det smutsigt? tvätta" – annars jeansexemplet med Wear (Avraz manus V2, PDF `2026-12-24_RESET-WEAR_Den-ska-i-tvätten_v2.pdf`) | "Den ska i tvätten! Nej, den är ju helt fin." | utkast (v3) | – | – |
| 039 | 2026-12-24 | Home | Gästen som stannade – gästerna går, matoset blir kvar i soffan (manus-PDF `2026-12-23_RESET-HOME_Gasten-som-stannade_v1.pdf`, ChatGPT) | "Alla gäster gick. En stannade kvar." | schemalagd 29 dec (v2) | Instagram, TikTok | organisk |
| 040 | 2026-12-24 | Wear | Ingen tvättmaskin i rymden – kunskapshook, tröjan som slängs i rymden mot tröjan som hängs tillbaka (manusagenten; v1 byggd 2026-12-26 med Avraz AI-klipp; CD video runda 1: revision till produktion (6/10), v2 byggd 2026-12-26; AI-märks vid publicering) | "I rymden tvättar ingen sina kläder." | utkast (v3) | – | – |
| 041 | 2026-12-25 | Wear | Kära mormor – brev till en levande mormor som sydde i knappen, varumärkesfilm (Avraz manus V3, PDF `2026-12-25_RESET-WEAR_Kara-mormor_v3.pdf`); inget material för scenen finns än | "Kära mormor, du märkte den före mig." | manus | – | – |
| 042 | 2026-12-25 | Wear | Kläder som överlevde civilisationer – Ötzis rock (5 300 år) mot favorittröjan som tappade formen (Avraz idé) | "Den här rocken är 5 300 år gammal." | manus | – | – |
| 043 | 2026-12-25 | Move | Hall of Fumes – tävlingen om de mest illaluktande sneakersen sedan 1975, sedan "den svåraste tävlingen är i hallen hos någon annan" (Avraz idé) | "I USA har stinkande skor vunnit pris." | manus | – | – |
| 044 | 2026-12-26 | Move | Hans skor – dottern ringer pappa i gråt, hon tror hon måste lämna Johan, det är hans skor; bara en samtalsskärm (Avraz idé och dialog) | "Pappa…" / "Jag tror jag måste lämna Johan." | manus | – | – |
| 045 | 2026-12-26 | Wear + Move | Detaljen som inte syns – outfitens osynliga detalj, produktduo med grundaren (Avraz manus V1, PDF `2026-12-25_RESET-WEAR-MOVE_Detaljen-som-inte-syns_v1.pdf`); CD video runda 1: revision till produktion (5/10); v2 byggd efter revisionen, i UTKAST `wear-move_detaljen-som-inte-syns.mp4` | "Vad syns aldrig i en outfitvideo?" | utkast (v2) | – | – |
| T01 | 2026-11 | Alla | Molly Sjöwall, 4 sprayer | – | publicerad | Meta | betald |
| T02 | 2026-11 | ? | Ebba Wernlund | – | publicerad | Meta | betald |
| T03 | 2026-11 | ? | Johanna Isacsson | – | publicerad | Meta | betald |
| T04 | 2026-11 | ? | Lara Osman | – | publicerad | Meta | betald |
| T05 | 2026-11 | ? | Sofia Lindström | – | publicerad | Meta | betald |
| T06 | 2026-11-28 | ? | Åsa Wallenrud | – | publicerad | Meta | betald (afaa017c) |
| E01 | 2026-11 | Wear | Deodorant för kläderna – en produkt | – | publicerad | Meta | betald (Wear "Deodorant för kläderna") |
| E02 | 2026-11 | Paket | Samma som E01 men Kit 3-pack | – | publicerad | Meta | betald (Wear Deodorant – Kit 3-pack) |
| E03 | 2026-11 | Alla | Black week | – | publicerad | Meta | betald (Reset_blackweek) |
| E04 | 2026-12-20 | Night | Sommarminnen – doft och minne (Drive `RESET-NIGHT-Elin-Sommarminnen-v2.mp4`) | "Vet du varför så många förknippar doften av lavendel med lugn och ro?" | publicerad 24 dec (v2) | Instagram, TikTok | organisk |

## 2. Resultat och lärdomar

### Lärdomar
Det vi vet nu. Varje punkt säger vilka resultat den bygger på. Lärdomar som gäller alla videor förs in i `brand/regler.md` eller `brand/bank.md`.
- **"Deodorant för kläderna" + en produkt (Wear) + konkreta plagg + tre enkla steg säljer bäst.** Samma video med Kit 3-pack sålde 0. (E01 7 köp, CPA 338 kr, mot E02 0 köp – 16–29 nov)
- **Hög CTR betyder inte köp.** Molly har högst CTR men dyra köp – bra för räckvidd och nyfikenhet, inte för försäljning. (T01 7,4 % CTR, CPA 1 384 kr – 16–29 nov)
- **Kampanjbudget sprider budgeten ojämnt.** 55 % gick till två Trybe-annonser, de flesta andra fick under 100 exponeringar – för lite data för att utse vinnare bland våra egna. Våra nya videor har knappt fått budget. (13–19 och 16–29 nov) → Testa med lika budget per annons (ABO).
- **Publiken är äldre än vi trott.** 84 % av spend gick till 45+ (55–64 35 %, 45–54 32 %, 65+ 17 %). → Testa videor för 45–65 (tradition, fina plagg, hemmet). (13–19 nov)
- **CPM är mycket hög** (ca 500–780 kr, normalt 60–150) → bredda målgruppen. (båda perioderna)
- **Kassan blev bättre:** 9 % av kundvagnarna blev köp 13–19 nov, 44 % 16–29 nov.
- **Ungefär hälften av länkklicken når inte landningssidan** → kolla laddtiden i mobilen. (16–29 nov: 330 klick → 168 visningar)

### Iakttagelser (Creative Director)
Enstaka fynd från granskningar. Ett fynd blir regel när det setts i minst tre annonser eller i resultat från två perioder (`.claude/agents/creative-director.md`).

| Iakttagelse | Annonser | Status |
|---|---|---|
| En bild säger emot rösten (grimas på "fräschar upp", ungt par utomhus på "middagen", bekymrad min när produkten presenteras). AI-klipp med talande mun ger lätt grimaser – välj sekunden bild för bild | 036, 037 | 2 av 3 |
| Manuset kräver material som inte finns (samma man i flera scener, ålder, plagg, hela inledningen i rymden, samma soffa i alla scener) | 036, 039, 040 | 3 av 3 – delvis åtgärdat med *måste/gärna* (§4). **Ingen regel (Avraz, 2026-12-24):** manusförfattaren får tills vidare skriva oberoende av material |
| Delningsraden går inte att förstå direkt och pekar inte ut någon att skicka till | 040 | 1 av 3 |
| Omslag i Buffer: Avraz valde människor och resultat i stället för hookrutan (036, 032). Ett val, inget bevis och ingen regel (Avraz, 2026-12-22) – vilket omslag som är bäst vet vi inte. Ändra inte omslag Avraz har valt | 032, 036 | blir regel bara om resultat visar det |
| Avraz ratar AI-bilder som syns vara AI (person som pratar till kameran utan att höras, plagg som åker på som av sig självt) och scener som ser billiga ut (spray mot plagg i badrum) | 037 | 1 av 3 (Avraz feedback 2026-12-23) |
| Löftet om lösningen kommer först efter 5 s (regel 3), här ca 7 s | 038 | 1 av 3 |
| Produkt, delningsrad och slutbild tar ungefär halva videon, utan ny anledning att stanna efter vändningen (regel 11) | 042, 044 | 2 av 3 |
| Inläggstextens första rad avslöjar vändningen som videon bygger sin förväntan på | 044 | 1 av 3 |
| Manuset säger mer än källan stödjer (soporna som brinner upp utan källa; presens om en tävling senast belagd 2018) | 040, 043 | 2 av 3 |
| Inläggstexten har fler än fem hashtags | 043 | 1 av 3 |
| Samma stillastående tagning av grundaren återanvänds i flera fraser, så mitten och slutet ser ut som en och samma bild | 045 | 1 av 3 |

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
| 026 | 13–19 nov | 15 | 26 | – | – | – | 0 | – | – |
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
| 026 | 16–29 nov | 15 | 26 | – | – | – | – | – | – |
| 022 v6 | 16–29 nov | 6 | 15 | – | 6,7 % | – | 1 | 6 | – |
| **Totalt** | 16–29 nov | 5 901 | | | | 25 | 11 | 536 | |

Perioderna överlappar (16–19 nov finns i båda). Övriga annonser (bilder, linnespray m.fl.) fick under 45 kr var och är inte med.

### Organiska resultat (TikTok, Reels)
| ID | Plattform | Datum | Visningar | Tittartid | Delningar | Sparningar | Kommentar |
|---|---|---|---|---|---|---|---|
| | | | | | | | Inga organiska resultat inlagda än |
