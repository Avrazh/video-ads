---
name: bygg
description: Bygg en RESET-videoannons från Avraz material på Google Drive – hämta klipp och ElevenLabs-röst, importera till assets, skriv ad.yaml, klipp med tools/build_ad.py, granska kontaktark och ljud, ladda upp videon till Drive, committa byggfilerna och slå ihop PR. Använd när Avraz ber om en video, en ny version eller en ändring i en annons.
---

# /bygg – från Drive till färdig video

Läs `brand/regler.md` §4, §6 och §7 och `tools/README.md`. Förbuden står i `CLAUDE.md`. Svara på svenska.

## 0. Manuset
- Utgå från ett godkänt manus (`CLAUDE.md`, *Godkännande och feedback*): en manus-PDF i `Manus/Godkända för produktion` (1HeGBk4xS0y-1Ff05G8QnLzsgEYiCSKNi) – även från andra agenter (t.ex. ChatGPT) – eller ett manus Avraz själv ber dig bygga. Saknar PDF:en annonsmapp: skapa `ads/NNN-…/` (nästa lediga nummer), för över manuset till README:n och skriv källan (PDF-namnet). Kontrollera manuset mot förbuden i `CLAUDE.md` innan rösten görs.

## 1. Hämta material
- Sök i biblioteket: `python3 tools/materialsok.py <ord> --ark ark.jpg` (synonymer, kontaktark – titta på det). Välj det bästa som finns (`regler.md` §4).
- Variera materialet: `python3 tools/materialanvandning.py <sökord>` – välj hellre klipp som använts sällan och inte i de senaste annonserna.
- Hitta nya filer: Drive `search_files` med `parentId = '<mapp-id>'` eller `modifiedTime > '<tid>'` (mappar i CLAUDE.md).
- Ladda ner till scratchpad (en ny mapp per hämtning). Stora filer: hämta `uuid` ur HTML-svaret och lägg till `&uuid=`.
- Titta på allt: kontaktark per klipp (`fps=N/längd,scale,tile=8x1`, `pad` något större än skalan). Notera vad varje klipp visar och vid vilka sekunder.
- Kolla rättigheter (vattenmärken, @-namn). Ta bort andras text bara om Avraz har rätten (`tools/extra/ta_bort_text_*.py`, OpenCV-inpainting).

## 2. Importera
- Bara det som används → `assets/video/footage/<namn>.mp4`, 1080×1920 H.264 (`scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920`, crf 21, `-an`, **behåll källans fps** – tvinga inte 30). Korta långa klipp. Röst → `assets/audio/voiceover/reset-NNN-….mp3`.
- Namn: `avraz-…` (egna), `stock-…` (Pexels), `ai-…` (AI), `ref-…` (andras). Lägg till en rad i `assets/KATALOG.md` (innehåll, tider, källa/Drive-id).

## 3. Rösten
- Finns ingen röst i `ads/NNN-…/v1/` och manuset är godkänt: generera den enligt `regler.md` §6 (2 tagningar, kontroll även med `tools/uttal.py`, välj en). Spara som `v1/röst.mp3`, uppdatera ordlistans tider i README och ladda upp rösten till Drive-mappen `12 Röster`.
- Dela i fraser: `ffmpeg -i röst.mp3 -af silencedetect=n=-35dB:d=0.2 -f null -` + manuset (tal-till-text om det finns).
- `audio.voiceover_parts`: en del per fras `{file, start, end}` + `{silence: 0.12–0.2}` mellan. Snabba inte upp rösten (tempot sätts med ElevenLabs `speed`, `regler.md` §6) – korta bara pauserna. Längden på varje bild = (end − start) + paus.
- Texten i bild = rösten **ordagrant**, en textrad per fras.

## 4. ad.yaml
- Ny mapp `ads/NNN-namn/vX/` (ändra aldrig en levererad version). Gärna ett litet Python-skript som räknar längderna och skriver yaml.
- Segment: `{source, start, dur, out?, crop?, text, style?}` eller `{image, dur, text}`. `out` ≠ `dur` ger slow motion/snabbare.
- Bild per fras, ny bild var 1–2 s, bilden matchar ordet, ingen flaska före lösningen, text över tom yta (`style: {text_y: …}`).
- Slutbild: `endcard: {style: minimal, packshot, packshot_size?, tagline: "Tar bort dålig lukt och fräschar upp.", offer, cta, footer: "60 dagars pengarna-tillbaka-garanti", duration}`. CTA-rösten får ligga över slutbilden.
- Stil: `{watermark: false, text_y: 0.62, text_size: 56–64, box_opacity: 150–170}`.
- Säker yta (Reels/TikTok): `style: {text_width: 0.68, text_x: 0.46, text_y: 0.6}`, radbrytningar för hand; slutbilden `text_width: 0.64, packshot_size: [0.58, 0.28]`. Kontrollera en bildruta med röda marginaler (vänster 6 %, höger 16 %, botten 25 %).
- Mot skakningar: `fps: 25` om källorna är 25 fps, `stabilize: true` på handhållna klipp, undvik kraftig slow motion (<0,6×).

## 5. Bygg och granska
- `python3 tools/build_ad.py ads/NNN-…/vX/ad.yaml`
- Kontaktark av hela videon (fps 1,5–2) – läs det: rätt bild på rätt ord, ingen text över ansikten/produkt, inga oönskade plagg/flaskor, läsbar text.
- Ljud: `ffmpeg -i v.mp4 -af ebur128 -f null -` → ca −15 LUFS.
- Fixa och bygg om tills det stämmer.

## 6. Leverera
- README i `ads/NNN-…/` (koncept, mallen ifylld, vad varje version ändrar) och en rad i annonsregistret i `results/logg.md`.
- Ladda upp videon en gång till Drive `Video/1 Utkast` med `tools/drive_upload.py` (namn `produkt_vinkel.mp4`, se CLAUDE.md) och skriv Drive-id:t i README:n. Avraz flyttar den till `3 Organiskt – publicerat` om han använder den (`CLAUDE.md`, *Godkännande och feedback*).
- Flytta sedan manus-PDF:en till `Redan producerade` (`CLAUDE.md`, *Godkännande och feedback*, Manus).
- Git: arbeta på den angivna grenen, `git fetch origin main && git checkout -B <gren> origin/main` före ändringar; commit med attribution-raderna (aldrig den färdiga videon, `CLAUDE.md`, *Arbetsflöde* – bara klipp, röst och byggfiler); push; skapa PR och slå ihop (merge) med `expectedHeadSha`; synka grenen mot main igen.
- Skicka videon med `SendUserFile` (komprimera med crf 25 om filen är över ~30 MB).
- Svara kort: tabell med tid · bild · röst, vad som ändrats, vad som saknas (klipp att filma), och PR-länken.
