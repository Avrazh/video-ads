# RESET Videoflöde (mobilapp)

Appen visar videorna i Drive och låter Avraz (och hans bror) godkänna, flytta, ångra, be om ändring och beskriva nya videor. Den publicerar ingenting i Buffer eller Meta.

## Två delar
- **Sidan** (`index.html`, `ikon.png`) ligger på GitHub Pages, grenen `gh-pages`. Den innehåller inga uppgifter och ingen nyckel. Den ligger inte på Googles adress, eftersom Apps Script-sidor ofta inte går att öppna när man är inloggad på flera Google-konton.
- **Servern** (`Code.gs`) ligger i projektet **RESET Videoflöde** på script.google.com, kontot **hello@resetlabs.se**. Kör som: Jag. Åtkomst: Alla.

**Länken** är `https://avrazh.github.io/video-ads/#a=<id ur /exec-adressen>&k=<nyckel>`. Den är nyckeln till appen: den som har den kan flytta videor. Skriv den aldrig i chatten eller repot (som är publikt).

## Uppdatera
- **Sidan:** Claude lägger de två filerna på `gh-pages`. Avraz behöver inte göra något.
- **Servern (Avraz):** öppna projektet på hello@, byt ut allt i `Code.gs` mot [`Code.gs`](Code.gs), **Spara**, sedan **Implementera → Hantera implementeringar → pennan → Version: Ny version → Implementera**. Adressen blir densamma.
- **Byt nyckel** (om länken hamnat fel): kör `nyNyckel` och byt slutet på länken. **Stäng av:** arkivera implementeringen.
- **Från början:** nytt projekt, klistra in `Code.gs`, kör `start` (ger nyckeln i loggen), **Implementera → Ny implementering → Webbapp**.

## Så fungerar det
- **Byggs direkt:** ett nytt önskemål väcker den dagliga uppgiften via dess API-trigger (text `APP-ÖNSKEMÅL <oid>`), som då bara gör det önskemålet. Nyckeln ligger i Apps Script → Projektinställningar → Skriptegenskaper, `VACK_TOKEN`; skriv den aldrig någon annanstans. Högst 8 per dygn; resten, och allt om väckningen misslyckas, byggs kl 08.00. Ny nyckel: uppgiften på claude.ai/code/routines → Edit → API → Regenerate.
- **Prata in:** talet blir text direkt i webbläsare som klarar det (taligenkänning på svenska). Annars spelas det in (högst 3 min) och sparas i appens mapp; `lista` visar då *INSPELAT* och `tools/videoflode.py ljud <oid>` skriver ut det som text.
- **Ladda upp (+ → Ladda upp en video):** filen skickas i bitar om 4–8 MB via servern till `1 Utkast` (högst 500 MB) och fortsätter där den var om nätet bryts. Videor som laddas upp så har ingen annons i repot. Knappen visas bara om servern stöder det (`ladda: true` i `lista`).
- **Minne i telefonen:** listan, bilderna och de 30 senast sedda förhandsversionerna sparas i webbläsaren (IndexedDB), så att appen öppnas direkt. Läget i Drive hämtas ändå i bakgrunden varje gång.
- Regler för flytt: Utkast → Organiskt/Betalt, Organiskt eller Betalt → Utkast, kopia till Betalt. `3 Organiskt – publicerat` och `5 Betalt – använda i Meta` är låsta.
- *Inte aktuell* lägger videon i papperskorgen (30 dagar). Ägs filen av ett annat konto går det inte – då flyttas den till `Video/Inte aktuell`.
- Drive tillåter inte att videor spelas upp direkt på andra sidor. Skriptet hämtar därför filen i bitar. För att det ska gå snabbt gör Claude små förhandsversioner; saknas en hämtas originalet när man trycker på spela.
- Appens egna filer (förhandsversioner, `data.json`, `onskemal.json`) ligger i mappen `RESET Videoflöde – appens filer (rör inte)` i skriptkontots Drive.

## Claude
`tools/videoflode.py` (länken läses från `~/.reset_videoflode_url`: hämta den med Drive-kopplingen ur dokumentet **RESET Videoflöde länk**, ta bort omvända snedstreck och blanksteg, och skriv den till filen):
```
python3 tools/videoflode.py lista
python3 tools/videoflode.py forhandsvisningar [N]
python3 tools/videoflode.py data results/videoflode.json
python3 tools/videoflode.py onskemal <oid> byggs|klar
```
Titlar, tider och siffror finns i `results/videoflode.json`. Ändra i den och skicka hela filen med `data` (den ersätter det gamla helt). Alla fält är valfria:
```
{"videor": {"<drive-id>": {"fil": "wear_x.mp4", "titel": "…", "produkt": "WEAR", "metaNamn": "049 …",
  "gar": "2027-01-01T11:00:00Z", "ut": "2026-12-23T11:00:00Z", "siffror": "2 608 visningar · 14,6 sek i snitt",
  "forslag": true, "obs": "…",
  "meta": {"klick": "2,3 %", "kop": 7, "perKop": "347 kr", "spenderat": "2 429 kr", "status": "Pausad", "omdome": "…"}}}}
```
