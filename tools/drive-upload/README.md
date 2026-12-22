# Uppladdning till Google Drive (Apps Script)

Gör att Claude kan lägga färdiga videor direkt i Drive (Annonser → Video) i full kvalitet.
Skriptet körs i Avraz Google-konto och kan **bara skapa filer och byta namn på filer under "Annonser"** – inte läsa innehåll, flytta eller ta bort.

## Engångsinställning (Avraz, ca 10 min, på datorn)
1. Gå till **script.google.com** (inloggad med kontot som äger Annonser-mappen) → **Nytt projekt**.
2. Döp projektet till **RESET uppladdning** (klicka på "Namnlöst projekt" uppe till vänster).
3. Markera allt i `Code.gs`, ta bort det och klistra in innehållet i [`Code.gs`](Code.gs). Tryck **Spara** (diskettikonen).
4. **Distribuera → Ny distribution** → kugghjulet → **Webbapp**:
   - Beskrivning: `RESET uppladdning`
   - Kör som: **Jag**
   - Vem har åtkomst: **Alla**
   - Tryck **Distribuera**.
5. **Auktorisera åtkomst** → välj ditt konto → "Google har inte verifierat appen" → **Avancerat** → **Gå till RESET uppladdning (osäkert)** → **Tillåt**. (Det är ditt eget skript – varningen visas för alla egna skript.)
6. Kopiera **Webbappens URL** (slutar på `/exec`).
7. Skapa ett **Google-dokument** i din Drive som heter exakt **`RESET uppladdningslänk`** och klistra in URL:en där (bara länken). Dela det inte.

Länken fungerar som en nyckel – lägg den inte i chatten eller i repot. Claude läser den från dokumentet via Drive-kopplingen.

## Uppdatera till en ny version (senast 2026-12-22: PDF tillåts för manus)
1. **script.google.com** → **RESET uppladdning**.
2. Markera allt i `Code.gs`, ta bort det och klistra in nya [`Code.gs`](Code.gs). Tryck **Spara**.
3. **Distribuera → Hantera distributioner** → pennan (Redigera) vid den befintliga distributionen → **Version: Ny version** → **Distribuera**.
   Använd *inte* "Ny distribution" – då blir det en ny länk.
4. Ber Google om behörighet igen: godkänn som i steg 5 ovan.

Länken är densamma som förut, så inget behöver ändras i miljön.

## Så använder Claude det
```
python3 tools/drive_upload.py <mapp-id> fil.mp4=nytt-namn.mp4 [fler filer …]
python3 tools/drive_upload.py --byt-namn <drive-id>=nytt-namn.mp4 [fler …]
python3 tools/drive_upload.py --flytta <mapp-id> <drive-id> [fler …]
```
Namnbyte och flytt gäller bara video-, bild- och ljudfiler under Annonser. Vid namnbyte måste filändelsen vara densamma; vid flytt måste målmappen också ligga under Annonser.
Länken läses från `DRIVE_UPLOAD_URL` eller `~/.reset_drive_upload_url` (Claude hämtar den ur dokumentet i början av sessionen).
Nätverket i miljön behöver `script.google.com`, `script.googleusercontent.com` och `www.googleapis.com`.

## Stänga av
script.google.com → RESET uppladdning → **Distribuera → Hantera distributioner → Arkivera**. Då slutar länken fungera direkt.
