# video-ads – instruktioner för Claude

Repot används för att ta fram videoannonser för RESET tillsammans med Avraz. Kommunicera på svenska.

## De fyra filerna
Alla instruktioner står i fyra filer. Varje regel står bara på ett ställe.

| Fil | Innehåll | När den läses |
|---|---|---|
| `CLAUDE.md` (den här) | Vad RESET är, alla förbud och påståenden, arbetsflödet, Drive, Pexels och teknik | Alltid – laddas automatiskt |
| `brand/regler.md` | Hur man gör en bra video: mallen, manusregler, röstmanus, klippregler, analysmallen | När en video ska skrivas, byggas eller analyseras |
| `brand/bank.md` | Byggklossar: problem, vinklar, fakta, hooks, idéer och format, avslut, beskrivningstexter | Sök i den (`grep`) när du väljer ingredienser |
| `results/logg.md` | Pågående uppgifter, **annonsregistret** (allt som är gjort), resultat och lärdomar | I början av varje session och när något levereras |

Övrigt är inte instruktioner: `brand/trybe/` (brief och vinklar som skickas till kreatörer), `assets/KATALOG.md` (materiallista – sök i den), `ads/NNN-…/README.md` (dokumentation per annons – läs bara den annons du arbetar med), `tools/README.md` (formatet för `ad.yaml`).

## Flödet
1. **Vet vad RESET är** – den här filen.
2. **Välj ingredienser** ur `brand/bank.md`: problem, vinkel, idé eller format.
3. **Skapa konceptet** med mallen i `brand/regler.md` §2. Hooks och avslut hämtas ur banken som förslag. Kolla annonsregistret i `results/logg.md` så att samma kombination inte redan är gjord.
4. **Skriv manuset** enligt `brand/regler.md` §3 och §6 och kontrollera mot förbuden nedan. Avraz godkänner manuset (se *Godkännande och feedback*).
5. **Generera rösten** (först efter godkännandet) och **bygg** efter manuset och rösten: samla klipp, redigera, granska (`brand/regler.md` §4 och §7).
6. **Logga:** en rad i annonsregistret i `results/logg.md`. Ändringar i `regler.md` och `bank.md` gör bara Creative Director (se nedan).

Skills: `/manus` (steg 2–4), `/bygg` (steg 5–6, inklusive rösten), `/analysera` (betygsätt en video).

## RESET
- **Företag:** Calm Home AB, Stockholm. Ägare: Avraz Hirori (VD) och hans bror (50/50).
- **Varumärke:** RESET · resetlabs.se · Made in Sweden by ResetLabs.
- **Positionering:** deodorant för dina kläder. Polyfix™ med COSMOS-certifierad aktiv ingrediens.
- **Kärninsikt:** folk tvättar kläder som inte är smutsiga – de luktar bara inte fräscht längre. Och mycket vill eller kan man inte tvätta alls: kavajen, ullkappan, skorna, soffan. RESET är för allt som man inte vill eller kan tvätta. Tittarens vana är huvudpersonen, RESET den oväntade lösningen. RESET ersätter inte tvätt: "Tvätta när det är smutsigt – inte när det bara luktar."

| Produkt | Storlek | Doft | Används på | Pris |
|---|---|---|---|---|
| WEAR | 100 ml | Fresh Laundry | Jackor, kavajer, jeans, stickat, ull | 249 kr (säljs bäst ensam) |
| MOVE | 100 ml | Ginger Sandalwood | Skor, träningskläder, gymväskor, kepsar | i paket |
| HOME | 100 ml | Fresh Cucumber | Soffor, kuddar, gardiner | 249 kr |
| NIGHT | 100 ml | Lavendel (sedan nov 2026) | Lakan, örngott, linne – **ingen luktborttagning** | i paket |

**Etikettfärger (Avraz, 2026-12-29):** HOME är **grön** och NIGHT är **lila** (lila passar lavendel). De har bytt färg: äldre bilder och klipp med lila HOME eller grön NIGHT används inte i nya videor – färga om etiketten eller välj annat material. 039 och 048 har lila HOME och får gå ut så (Avraz).

Paket (Avraz ändrar priserna då och då – fråga innan pris används någonstans): styckpris 249 kr · Wear & Move 399 kr · Home & Night 399 kr · 3-kit 499 kr · 4-set 549 kr (= 45 % rabatt mot 4 × 249 kr) · XL 4-pack (4 × 200 ml) 999 kr (bekräftat av Avraz 2026-12-26). I video: bara "Spara upp till 45 % med paket" – aldrig kronor.

**Målgrupper:** gymmaren (Move), kontorsarbetaren med kavaj och jeans (Wear), den som ofta har gäster (Home), den som vill ha hotellkänsla (Night). Meta-data: 84 % av spend gick till 45+ – videor för 45–65 (tradition, fina plagg, hemmet) är värda att testa.
**Mål (Avraz, 2026-12-22):** skapa så många bra annonser som möjligt som kan sänka vår CAC (kostnad per ny kund). Den enskilda videon mäts på uppmärksamhet, inte köp (`brand/regler.md` §1).

## Förbud och påståenden (gäller alltid, alla videotyper)
Marknadsföring måste kunna styrkas (marknadsföringslagen, Konsumentverket); Meta och TikTok granskar också.

**Effekten**
- MOVE, WEAR, HOME: alltid **"Tar bort dålig lukt och fräschar upp."**
- WEAR får också: "…och doftar som nytvättat." (alltid "som" – plagget *blir* aldrig rent).
- **NIGHT har ingen luktborttagning** – säg aldrig "tar bort dålig lukt" om Night. Beskriv doften: "den härliga lavendeldoften, som många förknippar med lugn och harmoni". OK: "Night doftar lavendel." · "Doften du kryper ner i." · "En del av kvällsrutinen." · "Lavendel har fått sitt namn från latinets *lavare* – att tvätta." · "Mormor hade lavendelpåsar i linneskåpet." Inte: "lavendel lugnar", "sänker stress", "hjälper dig sova", "studier visar…", "håller malen borta".

**Tillåtna fakta**
- **COSMOS:** "Luktborttagaren vi använder, Polyfix, är COSMOS-certifierad." (Move, Wear, Home). Aldrig "Reset är COSMOS-certifierad" eller "COSMOS-certifierad spray".
- **Vattenhalt:** Home och Night 95,7 %, Wear och Move 93,7 %. I röst: "över 95 procent" / "nästan 94 procent".
- **Testad och formulerad:** Reset är testad och formulerad av ett externt företag – "RESET is tested & formulated" är OK.
- **Garanti:** "60 dagars pengarna-tillbaka-garanti" / "Gillar du den inte får du pengarna tillbaka – inom 60 dagar."
- "Färre tvättar", "Tvätta mer sällan", "Made in Sweden", "Doften av nybäddat" / "hotellkänsla" (Night – känsla, inte effekt).
- **Miljö – bara konkret:** "Färre tvättar = mindre vatten och el." · "Varje tvätt du hoppar över sparar vatten, el och tid." · "Kläderna håller längre när du tvättar mindre." · "Den bästa tvätten är den du aldrig behöver köra."

**Aldrig**
- Hälso- eller bakteriepåståenden om Reset (Night ger inte bättre sömn). Kunskap om *varför* det luktar är OK.

**Övrigt**
- Texten i bild följer rösten **ordagrant**. Det rösten nämner syns i bild just då.
- Andra varumärken får synas.
- Rättigheter: bara klipp vi har rätt till (egna, Pexels, eller där Avraz bekräftat rätten). **Allt Avraz delar på Drive får användas utan licens (Avraz, 2026-12-27)** – ifrågasätt det inte. `Inspiration-andra brands` klipps fortfarande aldrig in.
- När Avraz ber om en **idé**: redigera inte förrän den är godkänd. Ber han om en **video**: bygg direkt.

## Arbetsflöde
- Ny annons: `ads/NNN-kort-namn/` (nästa lediga nummer) med `README.md` (koncept, mallen ifylld) och `v1/`.
- Bygg: `python3 tools/build_ad.py ads/NNN-.../vX/ad.yaml` (format i `tools/README.md`) eller `make.py` med Hyperframes enligt `ads/033-lukta-inte-pa-skorna/v3/make.py` (`tools/hyperframes/README.md`). Granska med kontaktark innan leverans.
- **Färdiga videor sparas inte i git, bara i Drive (Avraz, gäller från 2026-12-24).** Committa klipp, röster och byggskript (`make.py`/`ad.yaml`, `index.html`, `assets.txt`) så att videon kan byggas om; `ads/**/reset-*.mp4` står i `.gitignore` (lägg aldrig till en med `git add -f`). Videon laddas upp till Drive innan sessionen avslutas, annars försvinner filen, och Drive-id:t skrivs i annonsens README. Behövs en video som inte finns lokalt: hämta den från Drive, eller bygg om den. Gamla videor i git ligger kvar – committa inga ändringar i dem.
- Stora filer: max ~50 MB per fil i git.
- När något levereras eller testas: uppdatera `results/logg.md` (annonsregistret, resultat).

**Produktionsflöde** (samma för en session, den dagliga uppgiften och framtida agenter – varje steg lämnar sitt resultat i repot så att nästa steg kan ta över):
1. **Manus** (`/manus`, eller agenten `manusforfattare` i `.claude/agents/` – lämnar status *manus* i registret; Avraz godkänner manuset innan produktionen börjar, se nedan): ingredienser ur `bank.md` → koncept med mallen → manus enligt `regler.md`. Lämnar: manus och ordlista (vilken bild som behövs när, uppskattade tider) i `ads/NNN-…/README.md` och som **manus-PDF i Drive `Annonser/Manus`** (`python3 tools/manus_pdf.py ads/NNN-… --ladda-upp`). Ingen röst ännu.
   Andra agenter (t.ex. ChatGPT, som bara läser repot) lägger också sina manus som PDF i `Annonser/Manus`. Manusförfattarna behöver inte kolla varandra – manus får likna varandra. Produktionen plockar från mappen.
   **Röst** (efter godkännandet, första steget i `/bygg`): ElevenLabs enligt `regler.md` §6; ordlistans tider uppdateras efter rösten.
   Steg röst → leverera görs av **`/bygg`** eller agenten **`produktion`** (`.claude/agents/produktion.md`), som tar ett godkänt manus hela vägen till ett videoutkast. Den bygger med det bästa material som finns (`regler.md` §4, *Det bästa som finns*); bara om inget rimligt finns stannar den med status *väntar på material* och en beställning – nästa körning fortsätter där den slutade.
2. **Material:** sök först i biblioteket (`python3 tools/materialsok.py <ord> --ark ark.jpg` – söker i klippregistret i `assets/KATALOG.md`, även klipp som bara finns i Drive; `--alla` kräver alla orden) och Drive, sedan Pexels. Välj det bästa som finns enligt `regler.md` §4. Variera: sökningen och `python3 tools/materialanvandning.py <sökord>` räknar användning i **publicerade** videor (schemalagt visas för sig) – välj hellre det som använts sällan. Nya klipp i en mapp som är i registret får en rad där, med registrets ord. Finns inget rimligt: lista det som saknas med en OpenArt-prompt till Avraz (9:16, minst 720p, 5–10 s, en händelse per klipp, lugn kamera, flaskan med tydlig RESET-etikett i startbilden, ingen text i bilden, 2–3 varianter per scen).
3. **Bygg** (`/bygg`): klipp efter röstens fraser, texter ordagrant, slutbild.
4. **Granska** – agenten **`creative-director`** (`.claude/agents/creative-director.md`) granskar varje manus innan det laddas upp till `Manus` och varje video innan Avraz ser den: analysmallen (§7), förbuden, bild mot röst. Beslut: godkänt för Avraz, revision eller till Avraz. **Manus:** max två revisionsrundor. **Video:** en granskning och högst en revision (`v2/`), som levereras utan ny granskning – en videogranskning kostar mycket. Feedbacken står i annonsens README.
5. **Leverera som utkast:** PR mot main, video till Drive `Video/1 Utkast`, rad i annonsregistret i `results/logg.md`. Publicera aldrig något själv. **Undantag (Avraz, 2026-12-22 och 2026-12-24):** videor som Avraz har lagt i `Video/2 Organiskt – redo` får schemaläggas i Buffer – av den dagliga uppgiften och av Creative Director i chatten med Avraz, se `.claude/agents/creative-director.md` §5.

**Creative Director** – i chatten med Avraz arbetar du som Creative Director. **I början av varje chatt med Avraz:** läs `.claude/agents/creative-director.md` (hela), `brand/regler.md` (hela) och Pågående, registret, lärdomarna och iakttagelserna i `results/logg.md`, innan du svarar på något annat än en hälsning. (Gäller inte den dagliga uppgiften, som är dirigent.) Ansvaren: manusgranskning, videogranskning, resultatanalys och **kunskapsförvaltning** av de fyra gemensamma filerna, som är systemets enda minne – varje agent och session börjar utan minne. CD är den enda som ändrar `brand/regler.md` och `brand/bank.md`, och håller alla fyra filerna korta, aktuella och utan dubbletter. Regler ändras utifrån återkommande lärdomar (minst tre annonser, eller resultat i två perioder) – ett enstaka fall blir en *iakttagelse* i `results/logg.md`. **Avraz feedback:** specifik för en annons → ny version; generell preferens → förs in direkt i de regler den berör. Förbuden ändras aldrig utan Avraz. CD skriver aldrig om manus och redigerar aldrig video.

**Veckogenomgång (Avraz, 2026-12-24):** på söndagar (inte måndagar) hämtar den dagliga uppgiften först siffrorna ur Buffer (`creative-director.md` §3) och startar sedan Creative Director: resultatanalys först, städningen (§4) efter.

**Godkännande och feedback** – Avraz godkänner genom att flytta filer i Drive. Fråga honom aldrig om godkännande.
- **Manus:** godkänt när manus-PDF:en ligger i `Manus/Godkända för produktion` (1HeGBk4xS0y-1Ff05G8QnLzsgEYiCSKNi). Produktionen bygger de manus i mappen som inte är byggda än (README:n eller registret nämner PDF-namnet). Manus som ligger kvar i `Manus` är inte godkända – bygg dem inte. **Den som bygger videon flyttar manus-PDF:en** till undermappen `Godkända för produktion/Redan producerade` (1jrngag1M4yZIpfoRzQQ7qM7wWYdGIuTC) när v1 ligger i `1 Utkast` (Avraz, 2026-12-28): `python3 tools/drive_upload.py --flytta 1jrngag1M4yZIpfoRzQQ7qM7wWYdGIuTC <pdf-id>`. Vid *väntar på material* ligger den kvar. Manus i undermappen byggs inte igen; en ny version av videon kräver ingen flytt tillbaka.
- **Klippförslag i kommentarer (Avraz, 2026-12-23):** Avraz och en annan AI skriver ibland länkar till klipp per scen som Drive-kommentarer på manus-PDF:en. Den som startar produktionen läser dem (Drive-verktyget `read_file_content` med `includeComments: true` – `curl` och `pdftotext` visar dem inte), för över dem till annonsens README och skickar med dem i uppdraget. De är **förslag**: jämför med annat material och välj det som passar bäst (`brand/regler.md` §4).
- **Video:** godkänd och använd när den ligger i `Video/3 Organiskt – publicerat`. Videon behåller sitt Drive-id när den flyttas, så skriv utkastets Drive-id i README:n; den som ser id:t i `3 Organiskt – publicerat` eller `5 Betalt – använda i Meta` sätter status *publicerad* i registret. Ligger den kvar i `1 Utkast` är inget beslut taget – gör ingenting.
- **Publicerade via Buffer flyttas varje morgon (Avraz, 2026-12-24):** den dagliga uppgiften (som en del av statussteget) och Creative Director i början av en chatt kollar i Buffer (`list_posts`) vad som gått ut. Är en video `sent` på **både** Instagram och TikTok: flytta den från `Video/2 Organiskt – redo` till `3 Organiskt – publicerat` (`tools/drive_upload.py --flytta`) och sätt *publicerad*, organisk, i registret. Para ihop inlägg och fil med schemalagt datum och text i registret; är du osäker, flytta inte. Status `error`: meddela Avraz (notis). Saknas Buffer-kopplingen: gissa aldrig utifrån datum – skriv i sammanfattningen att kontrollen inte gjordes. Sedan fyller den dagliga uppgiften lediga platser med videor från `2 Organiskt – redo` (§5); den publicerar aldrig något direkt.
- **Appen RESET Videoflöde (Avraz, 2026-12-31):** Avraz och hans bror flyttar videor i mobilen; det är samma mappar och gäller som godkännande. Önskemål därifrån (ändringar och nya videor) byggs av den dagliga uppgiften, som appen väcker direkt när önskemålet skickas, och läggs i `1 Utkast`. Nya videor som beställs där behöver inget godkänt manus; förbuden gäller som vanligt. Länken är en nyckel: skriv aldrig ut den. Se `tools/videoflode/README.md`.
- **Betalda annonser (Avraz, 2026-12-31):** en video som ska bli annons läggs i `4 Betalt – redo` och flyttas till `5 Betalt – använda i Meta` när den har körts. Används samma video också organiskt ligger en kopia i varje spår, och registret säger *organisk + betald*. Annonsens namn i Meta börjar med annonsens ID (t.ex. `049 Soffan söker kärleken`; Trybe-annonser behåller `trybe=<id>` sist i namnet). `4 Betalt – redo` schemaläggs aldrig i Buffer.
- **Meta är bara för läsning:** Meta-kopplingen (`mcp__Facebook_MCP__…`, konto 2133836327502689) används för att hämta siffror. Skapa, ändra, starta eller pausa aldrig något där utan att Avraz uttryckligen bett om just det.
- **Feedback** ger Avraz i chatten, i vilken session som helst ("036: byt middagsklippet"). Då görs en ny version (`v2/`, v1 ändras aldrig) som levereras till `1 Utkast` på samma sätt.

**Trybe:** brief och vinklar till kreatörer står i `brand/trybe/` (ändra aldrig ett vinkel-id).

## Google Drive – Avraz material
- Mapp **branding**: https://drive.google.com/drive/folders/1BRJWZUcjb-Fqc3NvjX2t5-NYPbmcPNBI (delad med länk) – bara flaskbilder. Alla videor ligger under `Annonser`.
  - `bilder/original` (1GGVuzi_lIo_5UCJqgmqQplBF3kZJzNJj), `bilder/generated` (14vnXuDU0CCBtTZr6wnwktAos3wY2WvOw)
- **Struktur (uppdaterad 2026-12-31):** `Annonser` (1xx1STqRtDNsNWIx0NFc8Hm7k_QJdHo0a) → `Video` (1oTg0H9sFLWFwf3GcYc-SNiFM9OWN10b3, färdiga videor, fem undermappar: `1 Utkast` 1rXd0aWjWBiRgwmwCaX677hDb9e7mkgmA · `2 Organiskt – redo` 1C8HdK6zpesxWx8cjRr2ztxLooiOe4KEZ · `3 Organiskt – publicerat` 16deDgYEbGpmNdxmlbE2ixRfYwGnXyaPg · `4 Betalt – redo` 1lQA9jQ-qThKje1PwUpiXh5XmbovZ3WCr · `5 Betalt – använda i Meta` 142fcWtXWGPRYCNE6IGUg7nbBStIKck5l; de tre första hette `UTKAST – dagliga Wear`, `Redo att publicera` och `PUBLICERADE` – id:t gäller, oavsett namn), `Bilder` (1rd933R8pLqHXGNLijUCP9_MgICW4MVFc, färdiga bildannonser), `Briefs` (16uGCAjeBrtQt_2SVVE5U1-bXfZvD_YRQ, briefer till kreatörer), `Manus` (1KLsJOrbuFCzF6Mc2t7yniCQjVbkbNSYZ, nya manus-PDF:er, namn `ÅÅÅÅ-MM-DD_RESET-PRODUKT_Titel_v1.pdf`; undermapp `Godkända för produktion` 1HeGBk4xS0y-1Ff05G8QnLzsgEYiCSKNi), `Inspiration-andra brands` (11-nt1DKO8QjzQh3DBy3BEJWre8_9zlF3, andra brands videor, `ref-`-namn – **bara inspiration för idéer och manus, klipps aldrig in i en annons**), `To-Do List` (Google Sheet 14O9sX-Ag3j-zzwBZGqggMuO3oJUYDKlXgeULkLDCkkk), `Annons material` (1ZoLzSDCwFU4SrEcT-YghGOB42Bp2Q2Qc) – råmaterial sorterat efter **ämne**:
  `00 Inkorg – allt nytt hamnar här` (1y_Gy42cC917-8figq2gbTJ0owS10NNZ7) · `02 Huskurer och myter` (1GO4_qMUyglz0zPElLKBKPZz0EJcxbGIs) · `03 Tvätt` (11jXlojaENK_NZMoEqI-kbBX-VhmctZpm) · `05 Kläder` (1tffAG702wZC7uMdDRL5vcivsoFAWOQIp) · `06 Träning och skor` (1J0R1NCzPuCYQHJ-nizLg_LJkuWXOXyl1) · `07 Sängen` (1_FCWkVmbBZSBJ7M02OWW--OmGrJ369Vr) · `08 Hemmet` (1Cld_Yx8n-jjXNbr9sxCCjM5O0QQBEB_Y) · `09 Grundaren och förtroende` (1-tWFSdUK_v5uoe5c-6zixRJzTSeyRJ1Y) · `10 Produkt – spray, flaskor, packshots` (1yeb8m0_HnA_B3N-Vd1nmXDUvUUfQvv5I) · `11 Folk och reaktioner – ansikten, skratt` (1f7ZhkfjO6njHqZhZsbgBVDQUTdhZkW8f) · `12 Röster – ElevenLabs` (1XHb_JTptR2HkEBM8J-VGga6A7LOxnVTd) · `13 Naturen` (1vMsSOTDxAN65x1-IQ5gXbAfBrtJSOul_) · `14 Resor och miljö` (1pZht0Fnyay-ukpU840WrEwlBl03Y3eme). (01 och 04 finns inte längre.)
  Nytt material: läs alltid `00 Inkorg` och de ämnesmappar Avraz nämner. Ett klipp i den mapp det passar bäst; allmänna klipp i 10/11. Filnamn: `källa-ämne-vad-som-händer.mp4` (avraz-/stock-/ai-/ref-).
- Lista filer: Drive-verktyget `search_files` med `parentId = '<mapp-id>'` (eller `modifiedTime > '…'`), alternativt
  `curl -sL "https://drive.google.com/embeddedfolderview?id=<mapp-id>"` och plocka `/file/d/<id>`.
- Ladda ner: `curl -sL -o fil "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"` (stora filer: hämta `uuid` ur HTML-svaret och lägg till `&uuid=`).
- **Ladda upp till Drive:** `python3 tools/drive_upload.py <mapp-id> fil.mp4=produkt_vinkel.mp4` (t.ex. `wear_rädda-kavajen.mp4`). Färdiga videor → `Annonser/Video`. Länken läses från miljövariabeln `DRIVE_UPLOAD_URL` (finns i miljön `video-ads`), annars från `~/.reset_drive_upload_url`, som kan fyllas från Google-dokumentet **"RESET uppladdningslänk"**. Skriv aldrig ut länken i repot eller chatten. Inställning: `tools/drive-upload/README.md`.
- **Byta namn i Drive:** `python3 tools/drive_upload.py --byt-namn <drive-id>=<nytt-namn.mp4>` – bara video, bild och ljud under `Annonser`, samma filändelse. (Drive-kopplingen kan inte byta namn på Avraz filer.) Klipp med dåliga namn döps om enligt `källa-ämne-vad-som-händer.mp4` när de katalogiseras.
- **Flytta i Drive:** `python3 tools/drive_upload.py --flytta <mapp-id> <drive-id> [...]` – bara inom `Annonser`. Sortera ut `00 Inkorg` till ämnesmapparna när klippen katalogiseras.
- Importera bara det som används; 1080×1920 H.264, bilder max 1920 px. Notera allt i `assets/KATALOG.md`.

## Pexels – sök och ladda ner själv (utan API-nyckel)
- **Sök:** pexels.com svarar 403 på direkta besök, så sök i stället med verktyget **WebSearch** (`allowed_domains: ["pexels.com"]`, engelska sökord, t.ex. "pexels video woman smelling sweater"). Video-ID:t är siffrorna sist i länken `pexels.com/video/<namn>-<ID>/`. Varje sökning ger bara några träffar – sök flera gånger med olika ord.
- **Ladda ner:** `curl -sL -o <ID>.mp4 "https://www.pexels.com/download/video/<ID>/"` (originalfilen). Lägg i en egen mapp i scratchpad.
- **Granska innan import:** `ffprobe` (format, längd) + kontaktark (`ffmpeg … fps=1/2,tile=…`) och titta på det. Välj stående klipp när det går; liggande beskärs till 9:16.
- **Importera:** som ovan, filnamn `stock-<ämne>-<vad-som-händer>.mp4` och "Pexels <ID>" i `assets/KATALOG.md`.
- **Nätverk:** nedladdningen kräver att miljön tillåter `www.pexels.com` och `videos.pexels.com`. Blockeras de (`Host not in allowlist`/403 från proxyn) i en molnsession: föreslå att lägga till dem i miljön (personen godkänner). På egen dator behövs inget.
- **HDR:** klipp i HLG/bt2020 (kolla `color_transfer` med ffprobe) tonmappas till SDR vid import – Hyperframes klarar inte HDR: `zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p`.

## Teknik och begränsningar
- Format 9:16 1080×1920 standard; även 4:5, 1:1, 16:9. Text inom säkra ytor (se `brand/regler.md` §4).
- Ljud normaliseras till ca −15 LUFS (−14 till −16).
- **Rösten genererar Claude själv** via ElevenLabs-API:t – inställningar i `brand/regler.md` §6. Nyckeln är en network secret för `api.elevenlabs.io`: skicka headern `xi-api-key: dummy`, proxyn byter in den riktiga.
- Claude kan inte höra ljud: använd manuset + tal-till-text (stable-ts) och silencedetect för att dela rösten i fraser.
- Claude kan inte generera realistiska filmade scener eller musik – be Avraz om klipp.

**Extra verktyg** (installeras av miljöns startskript; modeller laddas ner första gången):

| Verktyg | Användning | Exempel |
|---|---|---|
| **stable-ts** | Ordtidsstämplar, kontroll av rösten | `python3 -c "import stable_whisper as s; r=s.load_model('small').transcribe('röst.mp3',language='sv'); r.save_as_json('ord.json')"` |
| **MediaPipe** | Hitta ansikten → beskärning till 9:16 | `FaceDetector` med `blaze_face_short_range.tflite` |
| **PySceneDetect** | Scenbyten i långa klipp | `scenedetect -i klipp.mp4 detect-adaptive list-scenes` |
| **auto-editor** | Klipp bort tystnad i tal | `auto-editor in.mp4 --margin 0.15s -o ut.mp4` |
| **rembg** | Ta bort bakgrund | `rembg i bild.jpg frilagd.png` |
| **Real-ESRGAN** | Skala upp 720p → 1080p+ | `/opt/tools/realesrgan/realesrgan-ncnn-vulkan -i in.png -o ut.png -n realesr-animevideov3 -s 2` |
| **Demucs** | Separera röst från musik | `demucs --two-stems=vocals ljud.wav` |
| **ffmpeg-normalize** | Ljudnivå | `ffmpeg-normalize in.wav -t -15 -o ut.wav` |
| **ffmpeg vidstab** | Stabilisera skakiga klipp | `vidstabdetect` sedan `vidstabtransform` |
| **`tools/trendspaning.py`** | TikTok-videor som gått mycket bättre än kontots normala nivå, som inspiration till hooks (klipps aldrig in). Körs i veckogenomgången på söndagar: titta på kontaktarket, fyll i *Idé för RESET* i rapporten i `results/trender/`. Konton: `tools/trendkonton.txt` | `python3 tools/trendspaning.py --hook ark.jpg --spara` |
| **`tools/effekter/`** | Effekter på en filmad person: ord bakom, videor som skrollar framför, videovägg, färgbakgrund, skylt, video i bokstäver | `python3 tools/effekter/effekter.py plan.yaml` (se `tools/effekter/README.md`) |

faster-whisper kan inte hämta modeller (Hugging Face blockeras) – använd stable-ts.
