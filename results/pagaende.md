# Pågående och öppna uppgifter

Läs den här filen i början av en ny session. Uppdatera den när något blir klart eller tillkommer.
Senast uppdaterad 2026-12-21.

## Pågående
- **Daglig Wear-video** (schemalagd uppgift `trig_012y5c3xHS4RDFNx3AxmmaNS`, Sonnet 5.5, varje dag kl. 08.00 svensk tid).
  - Utkasten hamnar i Drive `Annonser/Video/UTKAST – dagliga Wear` (1rXd0aWjWBiRgwmwCaX677hDb9e7mkgmA) och loggas i `brand/dagliga-wear-logg.md`.
  - Första provkörningen gjordes 2026-12-21. Granska de första videorna och justera uppgiftens instruktion efter Avraz feedback.

## Öppna
- **033 v4:** visa en riktig gymväska när rösten säger "gymväskan" (Carolina 4–6 s, eller sök Pexels på duffle bag/sports bag). Gör också "Svett" och "Låt torka" tydligare.
  - Regel: varje sak rösten nämner ska synas i bild just då.
- 031: ett riktigt klipp där någon borstar kläder.
- 030: AI-bild på loppor.
- Manus som inte är byggda än: "Va? Finns det en spray för luktande skor?" och Trybe V16 "Hemmets lukt".
- Hundmanuset med Jenna ska spelas in igen med Elise. Elise finns inte bland de sparade rösterna, så hon måste läggas till från röstbiblioteket.
- Resultat från Meta-testerna ska föras in i `results/log.md`.
- 023 grundarvideon.
- Avas mejl från 11 december.

## Så fungerar det nu (miljön `video-ads`)
- **ElevenLabs via API:** nyckeln är en network secret för `api.elevenlabs.io`.
  - Skicka headern `xi-api-key: dummy`; proxyn byter in den riktiga nyckeln.
  - Röst Peter `oJEeOXECH9V31Oci9WHK`, modell `eleven_v4`, speed 1,2. Mönster i `ads/033-lukta-inte-pa-skorna/v3/make.py`.
- **Drive-uppladdning:** länken ligger i miljövariabeln `DRIVE_UPLOAD_URL`, som `tools/drive_upload.py` läser själv.
- **Pexels:** sök med WebSearch, ladda ner med curl. Se CLAUDE.md.
