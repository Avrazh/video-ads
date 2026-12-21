# video-ads – RESET videoannonser

Här tar vi fram videoannonser för RESET (resetlabs.se) tillsammans med Claude.

## Instruktionerna – fyra filer
| Fil | Innehåll |
|---|---|
| `CLAUDE.md` | Vad RESET är, alla förbud och påståenden, arbetsflödet, Drive, Pexels och teknik |
| `brand/regler.md` | Hur man gör en bra video: mallen, manusregler, röstmanus, klippregler, analysmallen |
| `brand/bank.md` | Idéer, hooks, vinklar och beskrivningstexter |
| `results/logg.md` | Pågående uppgifter, annonslistan, dagliga Wear-loggen, resultat och lärdomar |

## Övrigt i repot
```
ads/NNN-kort-namn/     En mapp per annons: README.md (koncept) + v1/ v2/ … (ändras aldrig efter leverans)
assets/                Råmaterial – allt listat i assets/KATALOG.md
brand/trybe/           Brief och vinklar som delas med kreatörer på Trybe (+ PDF:er)
results/meta/          Rådata från Meta
tools/                 build_ad.py (format i tools/README.md), Drive-uppladdning, Hyperframes
```

## Så jobbar vi
1. **Idé** ur `brand/bank.md` → **manus och röst** med `brand/regler.md` (`/manus`).
2. **Avraz** filmar eller hämtar klipp som saknas och lägger dem i Drive.
3. **Claude bygger** videon och laddar upp den till Drive (`/bygg`).
4. **Vi lär oss** – resultat från Meta/TikTok skrivs in i `results/logg.md` och förbättrar reglerna och idébanken.
