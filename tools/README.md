# tools/build_ad.py

Bygger en färdig annons (mp4) från en `ad.yaml`.

```bash
python3 tools/build_ad.py ads/001-tvatta-bort-pengar/v2/ad.yaml
```

Kräver `ffmpeg`, Python 3 med `Pillow` och `PyYAML`, samt typsnittet Inter.

## ad.yaml

| Fält | Beskrivning |
|---|---|
| `output` | Var den färdiga filen hamnar |
| `format` | `"9:16"` (standard), `"4:5"`, `"1:1"`, `"16:9"` |
| `logo` | PNG med transparent bakgrund – visas litet överst och stort på slutbilden |
| `style` | Valfritt: `text_size` (78), `text_y` (0.27 = andel av höjden), `watermark` (true), `watermark_y`, `box_opacity` |
| `audio.voiceover` | Voiceover-fil; `voiceover_delay` i sekunder |
| `audio.music` | Musikfil (loopas, tonas ut i slutet); `music_volume` i dB (−18) |
| `audio.sfx` | Ljudeffekter: lista med `{file, at, volume}` (sekunder, dB). Färdiga i `assets/audio/sfx/`: spray, pop, boing, whoosh, ding |
| `audio.loudness` | Mål i LUFS (−16) |
| `segments` | Lista med scener, se nedan |
| `endcard` | `packshot`, `tagline`, `offer`, `cta`, `footer`, `duration` |

### Scener
- **Videoklipp:** `source`, `start`, `dur` (sekunder ur källan), valfritt `out` (visningstid, längre = slow motion), `crop` (ffmpeg `crop=w:h:x:y` i källans pixlar), `blur` (lista med `[x, y, w, h]` att sudda), `text`.
- `fit: blur` visar hela klippet i full bredd på en suddig, mörkad kopia av sig självt (för liggande klipp i stående format); `offset_y` flyttar bilden (andel av höjden).
- **Stillbild:** `image`, `dur`, `text` – får en långsam inzoomning.
- `text` med `\n` ger egna radbrytningar.
- `style` per scen skriver över den globala stilen, t.ex. `style: {text_y: 0.56, watermark: false}` när texten annars hamnar på ett ansikte.

Allt fylls ut till valt format (beskärs från mitten).
