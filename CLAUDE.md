# video-ads – instruktioner för Claude

Repot innehåller videoannonser. Kommunicera på svenska.

## RESET
- Varumärkesbrief (läs alltid först): `reset/brief.md`
- Material: `reset/assets/` (produktbilder, logga, klipp, ljud, referensannonser)
- Tidigare versioner och analyser: `reset/` (v1-feedback.md, reset_v2*.mp4, build-skript)
- Hook-bank och testresultat: `reset/hooks.md`

## Arbetssätt
- Annonser byggs med ffmpeg + Pillow (se `reset/build_v2_vo.py` som mall).
- Standardformat 9:16, 1080×1920, 30 fps. Text inom säkra ytor (inte översta 250 px / nedersta ~650 px).
- Ljud normaliseras till ca −14 LUFS.
- Claude kan inte höra ljud – be om manus/transkription.
- Undvik hälsopåståenden (sömn/andning), generella miljöpåståenden och "COSMOS-certifierad produkt" (det är ingrediensen som är certifierad).
