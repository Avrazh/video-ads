# video-ads – instruktioner för Claude

Repot används för att ta fram videoannonser för RESET tillsammans med Avraz. Kommunicera på svenska.

## Läs först
- `brand/brief.md` – produkter, priser, målgrupper, ton
- `brand/claims.md` – tillåtna och förbjudna påståenden (följ alltid)
- `brand/hooks.md` – hook-bank
- `results/log.md` – vad som fungerat

## Google Drive – Avraz material
- Mapp **branding**: https://drive.google.com/drive/folders/1BRJWZUcjb-Fqc3NvjX2t5-NYPbmcPNBI (delad med länk)
  - `video/` (1cfbd_VXVNYvcMVURBUzO0z65lXakc1Au) – nya klipp och annonser hamnar här
  - `bilder/original` (1GGVuzi_lIo_5UCJqgmqQplBF3kZJzNJj), `bilder/generated` (14vnXuDU0CCBtTZr6wnwktAos3wY2WvOw)
  - `Priser` (Google Doc), `A DEODORANT FOR FABRIC`, `Gammalt` (etiketter)
- Lista filer: Drive-verktyget `search_files` med `parentId = '<mapp-id>'`, eller
  `curl -sL "https://drive.google.com/embeddedfolderview?id=<mapp-id>"` och plocka `/file/d/<id>`.
- Ladda ner: `curl -sL -o fil "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"`
- Importerat hittills: se `assets/KATALOG.md`. Importera bara det som används; komprimera (bilder max 1920 px, jpg q88).

## Arbetsflöde
- Nytt material i `assets/inbox/`: titta på det, flytta till rätt mapp under `assets/` med namn enligt README, och notera vad det är.
- Ny annons: kopiera `ads/_mall/` till `ads/NNN-kort-namn/` (nästa lediga nummer). Fyll i README.md (koncept, hook, målgrupp) och skapa `v1/ad.yaml`.
- Bygg: `python3 tools/build_ad.py ads/NNN-.../vX/ad.yaml` (se `tools/README.md`). Granska med en contact sheet (ffmpeg tile) innan leverans: text och logga får inte täcka ansikten eller produkten – flytta med `style: {text_y: ..., watermark: false}` per scen.
- Nya versioner = ny mapp `vX`, ändra aldrig en levererad version.
- Uppdatera hook-banken och `results/log.md` när något testas.
- Stora filer: max ~50 MB per fil i git. Komprimera källvideor vid behov (H.264, 1080p).

## Produktionsflöde
1. **Claude** skriver koncept, inspelningslista med prompter (Seedream-startbild + videorörelse) och ElevenLabs-manus i `ads/NNN-.../README.md`.
2. **Avraz** genererar i OpenArt (Seedream för startbild → videomodell för rörelse) och röst i ElevenLabs manuellt, laddar upp i Drive `video/`.
3. **Claude** hämtar, sorterar in i `assets/`, klipper, lägger text, ljudeffekter och slutbild.

Riktlinjer för AI-klipp (ge dessa till Avraz i promptlistorna):
- 9:16, minst 720p (helst 1080p), 5–10 s, en händelse per klipp, lugn kamera.
- Flaskan med tydlig RESET-etikett i startbilden (använd produktbild som referens) – annars hittar AI:n på en egen flaska.
- Ingen text i genererade bilder/videor – Claude lägger all text.
- 2–3 varianter per scen. Undvik att händer vrider/greppar om flaskan.

ElevenLabs-manus: skriv med `<break time="..s" />`, utan pris och utan webbadress, och tajma mot scenlängderna.

## Avraz regler för annonser
- **Inga riktiga foton** på produkten – använd bara genererade (AI) bilder, de ser mer professionella ut.
- **Inget pris i videon** – varken i bild eller voiceover.
- **Voiceover ska inte läsa upp webbadressen** – den står bara i text på slutbilden.

## Teknik och begränsningar
- Format 9:16 1080×1920 standard; även 4:5, 1:1, 16:9. Text inom säkra ytor (ca 13–60 % av höjden).
- Ljud normaliseras till ca −14 till −16 LUFS.
- Claude kan inte höra ljud: be om manus/transkription; använd silencedetect för att hitta fraser och tajma bilder.
- Claude kan inte generera realistiska filmade scener, röst eller musik – be om klipp, ElevenLabs-filer och musik.
