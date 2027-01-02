# RESET Videoflöde (mobilapp)

Appen visar videorna i Drive och låter Avraz (och hans bror) godkänna, flytta, ångra, be om ändring och beskriva nya videor. Den publicerar ingenting i Buffer eller Meta.

## Sätt upp (Avraz, ca 10 min, på datorn)
Använd **hello@resetlabs.se**.

1. Gå till **script.google.com** → **Nytt projekt**. Döp det till **RESET Videoflöde**.
2. Öppna `Code.gs` i projektet, ta bort allt och klistra in innehållet i [`Code.gs`](Code.gs).
3. Tryck på **+** vid *Filer* → **HTML**. Döp filen till **index** (bara `index`). Ta bort allt i den och klistra in innehållet i [`index.html`](index.html). Tryck **Spara**.
4. Välj funktionen **start** högst upp och tryck **Kör**. Godkänn behörigheten (**Avancerat → Gå till RESET Videoflöde → Tillåt**).
5. Längst ner i loggen står en kod som börjar med `?k=`. Kopiera den.
6. **Implementera → Ny implementering** (heter **Distribuera** i vissa versioner) → kugghjulet → **Webbapp**. Kör som: **Jag**. Vem har åtkomst: **Alla**. Tryck **Implementera** och kopiera **webbappens URL** (slutar på `/exec`).
7. Sätt ihop länken: URL:en och koden direkt efter varandra, `https://…/exec?k=…`.
8. Skapa ett Google-dokument (delat med Avraz gmail) som heter exakt **`RESET Videoflöde länk`** och klistra in hela länken. Dela det inte med någon annan.
9. Öppna länken i mobilen och välj **Dela → Lägg till på hemskärmen**.

Länken är nyckeln till appen: den som har hela länken kan flytta videor. Lägg den aldrig i chatten eller i repot (som är publikt).

## Uppdatera
Klistra in de nya filerna, **Spara**, och sedan **Implementera → Hantera implementeringar → pennan → Version: Ny version → Implementera**. Då är länken densamma.
**Byt nyckel** (om länken hamnat fel): kör `nyNyckel` och byt slutet på länken. **Stäng av:** arkivera implementeringen.

## Så fungerar det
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
