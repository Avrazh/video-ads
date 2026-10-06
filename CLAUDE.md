# video-ads – instruktioner för Claude

Repot används för att ta fram videoannonser för RESET tillsammans med Avraz. Kommunicera på svenska.

## Läs först
- `brand/brief.md` – produkter, priser, målgrupper, ton
- `brand/claims.md` – tillåtna och förbjudna påståenden (följ alltid)
- `brand/hooks.md` – hook-bank
- `results/log.md` – vad som fungerat

## Arbetsflöde
- Nytt material i `assets/inbox/`: titta på det, flytta till rätt mapp under `assets/` med namn enligt README, och notera vad det är.
- Ny annons: kopiera `ads/_mall/` till `ads/NNN-kort-namn/` (nästa lediga nummer). Fyll i README.md (koncept, hook, målgrupp) och skapa `v1/ad.yaml`.
- Bygg: `python3 tools/build_ad.py ads/NNN-.../vX/ad.yaml` (se `tools/README.md`). Granska med en contact sheet (ffmpeg tile) innan leverans.
- Nya versioner = ny mapp `vX`, ändra aldrig en levererad version.
- Uppdatera hook-banken och `results/log.md` när något testas.
- Stora filer: max ~50 MB per fil i git. Komprimera källvideor vid behov (H.264, 1080p).

## Teknik och begränsningar
- Format 9:16 1080×1920 standard; även 4:5, 1:1, 16:9. Text inom säkra ytor (ca 13–60 % av höjden).
- Ljud normaliseras till ca −14 till −16 LUFS.
- Claude kan inte höra ljud: be om manus/transkription; använd silencedetect för att hitta fraser och tajma bilder.
- Claude kan inte generera realistiska filmade scener, röst eller musik – be om klipp, ElevenLabs-filer och musik.
