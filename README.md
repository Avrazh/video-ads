# video-ads – RESET videoannonser

Här tar vi fram videoannonser för RESET (resetlabs.se) tillsammans med Claude.

## Så jobbar vi

1. **Du delar** – lägg allt (bilder, klipp, ljud, skärmdumpar, anteckningar) i `assets/inbox/`, eller skicka i chatten. Claude sorterar och döper om.
2. **Vi planerar** – Claude skriver koncept, hooks, manus och inspelningslista i en ny mapp under `ads/`.
3. **Du producerar** – filmar klippen, gör voiceover i ElevenLabs.
4. **Claude bygger** – klipper ihop versionerna med `tools/build_ad.py`.
5. **Vi lär oss** – resultat från Meta/TikTok skrivs in i `results/log.md` och styr nästa runda.

## Struktur

```
brand/                 Allt om varumärket – läses inför varje annons
  brief.md             Produkter, priser, målgrupper, ton, kanaler
  claims.md            Vad vi får och inte får säga
  hooks.md             Hook-bank med idéer och testresultat

assets/                Råmaterial (återanvänds mellan annonser)
  inbox/               ← Släpp allt nytt här, osorterat
  brand/logo/          Loggor (PNG, transparent)
  brand/fonts/         Typsnitt
  images/packshots/    Produktbilder (flaskor)
  images/lifestyle/    Bilder i miljö (hem, gym, sovrum)
  video/footage/       Filmade klipp
  video/ads/           Färdiga/gamla annonser som källmaterial
  audio/voiceover/     Voiceovers (ElevenLabs m.m.)
  audio/music/         Musik
  references/          Andras annonser vi inspireras av

ads/                   En mapp per annonskoncept
  _mall/               Mall att kopiera för nya annonser
  001-tvatta-bort-pengar/
    README.md          Koncept, status, versioner, resultat
    v1/ v2/ ...        Varje version: ad.yaml, voiceover.md, färdig .mp4

results/log.md         Resultat per annons och version
tools/build_ad.py      Bygger en annons från ad.yaml
```

## Namngivning

- Annonser: `ads/NNN-kort-namn/` (001, 002 …)
- Färdiga filer: `reset-NNN-vX[-variant].mp4`, t.ex. `reset-002-v1-hook-sko.mp4`
- Klipp: `variant-motiv-NN.mp4`, t.ex. `move-spray-sko-01.mp4`, `night-sang-narbild-02.mp4`
- Bilder: `variant-motiv-format.jpg`, t.ex. `alla-fyra-staende.png`

## Ladda upp

github.com → rätt mapp → **Add file → Upload files** (max 25 MB/fil). Större filer: dela en Google Drive-länk i chatten.
