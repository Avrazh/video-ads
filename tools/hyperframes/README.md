# Hyperframes (test 2026-12-16)

[HeyGen Hyperframes](https://github.com/heygen-com/hyperframes) (Apache 2.0) renderar HTML + GSAP-animationer till MP4. Bra för animerade rubriker och "kinetic type" som ffmpeg-verktyget (`build_ad.py`) inte klarar.

## Köra
```bash
export DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_NO_UPDATE_CHECK=1   # ingen statistik till HeyGen
git clone --depth 1 https://github.com/heygen-com/hyperframes.git <scratch>/hf/repo
CLI="node <scratch>/hf/repo/skills/hyperframes/scripts/plugin-cli.mjs"
$CLI init <projekt> --skip-skills
# kopiera in index.html härifrån, lägg klipp i <projekt>/assets/ (v1.mp4 …) och gsap.min.js (npm pack gsap@3.15.0)
$CLI check --json      # lint: säker yta, läsbarhet, animationsfel
$CLI render -o out.mp4 # ~30 s för 9 s video
```
Kräver Node ≥ 22, ffmpeg och Chrome (finns i molnmiljön). GSAP laddas lokalt från `assets/` – CDN:er är inte öppna i nätverket.

## Mallar
- `deodorant-intro/` – 9 s, 1080×1920: "DEODORANT för dina kläder" → "Tvätta? Frysen? Doftspray?" (överstrukna) → "Spraya. Häng. Klart. RESET WEAR". Klipp: `ai-sov-partiklar-vaknar-i-ull`, `ai-sov-kvinna-luktar-pa-ermen`, `stock-kvinna-haller-graddvit-ulltroja`.
