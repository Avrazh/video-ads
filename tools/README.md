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
| `audio.voiceover` | Voiceover-fil; `voiceover_delay` i sekunder; `voiceover_end` klipper slutet |
| `audio.voiceover_parts` (del kan ha `tempo: 1.15` = snabbare utan tonhöjdsändring; videons längd = (end−start)/tempo) | I stället för `voiceover`: röst ihopklippt av delar, t.ex. `[{file: sv.mp3, end: 10.25}, {file: en.mp3, start: 0.1, end: 1.0}, {silence: 0.2}, {file: sv.mp3, start: 11.45}]` – för att korta pauser eller klippa in engelska produktnamn |
| `audio.music` | Musikfil (loopas, tonas ut i slutet); `music_volume` i dB (−18) |
| `audio.sfx` | **Används inte** – Avraz regel: aldrig ljudeffekter i videorna. Finns kvar så att äldre versioner kan byggas om: lista med `{file, at, volume}` (sekunder, dB) |
| `audio.loudness` | Mål i LUFS (−16) |
| `segments` | Lista med scener, se nedan |
| `endcard` | `packshot`, `tagline`, `offer`, `cta`, `footer`, `duration`, `style: minimal` (ljus, stillastående slutbild med mörk logga och produktbild i ram – rekommenderas; standard är mörk bakgrund med inzoomning), `packshot_focus: [x, y]`, `packshot_size: [bredd, höjd]` (andel av bilden, standard [0.62, 0.40]; t.ex. [0.88, 0.31] för liggande packshots) |

### Scener
- **Videoklipp:** `source`, `start`, `dur` (sekunder ur källan), valfritt `out` (visningstid, längre = slow motion), `crop` (ffmpeg `crop=w:h:x:y` i källans pixlar), `blur` (lista med `[x, y, w, h]` att sudda), `text`.
- `focus: [x, y]` (0–1) styr vilken del av bilden som blir kvar när den beskärs till formatet, t.ex. `[0.78, 0.5]` för att behålla högerkanten.
- `fit: blur` visar hela klippet i full bredd på en suddig, mörkad kopia av sig självt (för liggande klipp i stående format); `offset_y` flyttar bilden (andel av höjden).
- **Stillbild:** `image`, `dur`, `text` – får en långsam inzoomning.
- `text` med `\n` ger egna radbrytningar.
- `style` per scen skriver över den globala stilen, t.ex. `style: {text_y: 0.56, watermark: false}` när texten annars hamnar på ett ansikte.

Allt fylls ut till valt format (beskärs från mitten).

### Mjuk video (mot skakningar/ryck)
- `fps: 25` (överst i ad.yaml) – bygg i källans bildfrekvens. Pexels-klipp är ofta 25 fps; 25→30 dubblerar var femte bild och ser ryckigt ut. Standard 30.
- Slow motion (`out` > `dur`) räknar nu fram mellanbilder (minterpolate) i stället för att upprepa bilder.
- `stabilize: true` per segment – tvåpass-stabilisering (vidstab) för handhållna klipp.
- Stillbilder zoomas i dubbel storlek och skalas ner – ingen pixelhackig inzoomning.
- Proxyfiler: koda om **utan** `-r 30`, behåll källans fps.

### Säker yta för Reels/TikTok
- `style: {text_width: 0.68, text_x: 0.46, text_y: 0.6}` – texten högst 68 % av bredden, lite till vänster (knapparna sitter till höger) och ovanför beskrivningsfältet (undvik under ~0,72).
- Långa rader bryts automatiskt, även med manuella `\n`.

# Extra verktyg (installerade i miljön `video-ads`)
Installeras av miljöns startskript i nya sessioner. Modeller laddas ner första gången (Whisper från `openaipublic.azureedge.net`, Demucs från `dl.fbaipublicfiles.com`, MediaPipe från `storage.googleapis.com`).

| Verktyg | Användning | Exempel |
|---|---|---|
| **stable-ts** – ordtidsstämplar | När varje ord sägs → text i exakt takt med rösten, ord-för-ord-undertexter | `python3 -c "import stable_whisper as s; r=s.load_model('small').transcribe('röst.mp3',language='sv'); r.save_as_json('ord.json')"` |
| **MediaPipe** – ansikten | Hitta personen i bild → beskärning till 9:16 som följer ansiktet | `FaceDetector` med `blaze_face_short_range.tflite` (storage.googleapis.com/mediapipe-models/…) |
| **PySceneDetect** | Hitta klippen/scenbyten i långa klipp eller referensvideor | `scenedetect -i klipp.mp4 detect-adaptive list-scenes` |
| **auto-editor** | Klipp bort tystnad i prat-rakt-in-i-kameran | `auto-editor in.mp4 --margin 0.15s -o ut.mp4` |
| **rembg** | Ta bort bakgrund (frilagd flaska till packshots/bildannonser) | `rembg i bild.jpg frilagd.png` |
| **Real-ESRGAN** | Skala upp AI-klipp/bilder 720p → 1080p+ (långsamt utan GPU, korta klipp) | `/opt/tools/realesrgan/realesrgan-ncnn-vulkan -i in.png -o ut.png -n realesr-animevideov3 -s 2` (video: dela i bilder med ffmpeg) |
| **Demucs** | Separera röst från musik (t.ex. återanvända en kreatörs röst) | `demucs --two-stems=vocals ljud.wav` |
| **ffmpeg-normalize** | Ljudnivå i ett steg | `ffmpeg-normalize in.wav -t -15 -o ut.wav` |
| **ffmpeg vidstab** | Stabilisera skakiga mobilklipp (inbyggt i ffmpeg) | `vidstabdetect` sedan `vidstabtransform` |

faster-whisper är installerat men kan inte hämta modeller (Hugging Face-CDN blockeras) – använd stable-ts.
