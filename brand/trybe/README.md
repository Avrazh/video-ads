# Trybe – kreatörsbrief och vinklar

Allt vi delar med kreatörer på Trybe. **Markdown-filerna är originalet** – PDF:erna är exporter av det som faktiskt delades.

| Fil | Innehåll |
|---|---|
| [`brief.md`](brief.md) | Den generella kreatörsbriefen (om Reset, regler, avslut, checklista) |
| [`vinklar.md`](vinklar.md) | Vinkelbiblioteket – en vinkel per kort med fast id (V01, V02 …), status och resultat |
| [`pdf/ÅÅÅÅ-MM-DD/`](pdf/) | PDF:erna exakt som de delades på Trybe, en mapp per datum |
| [`logg.md`](logg.md) | Vad som ändrats, när och varför |

## Så uppdaterar vi
1. **Ändra i `brief.md` eller `vinklar.md`** (be Claude: "lägg till en vinkel om …" eller "uppdatera briefen med …").
2. **Ny vinkel = nästa lediga id** (V12, V13 …). Ändra aldrig ett gammalt id – då tappar vi kopplingen till resultaten. En vinkel som inte används längre får status *Pausad*, den tas inte bort.
3. **Skriv en rad i `logg.md`** (datum, vad, varför).
4. **Exportera ny PDF** och spara den i `pdf/<datum>/` när den delas på Trybe (Claude gör det med pandoc).
5. **Resultat:** när en Trybe-video har körts i Meta – skriv in den i vinkelns tabell (kreatör, Meta-namn, CTR, köp, CPA). Då ser vi vilka vinklar som säljer.

## Koppling till resten av repot
- Våra egna videor per vinkel står också i vinkelns kort (t.ex. `ads/027-sovande-lukt`).
- Meta-siffror: `results/log.md` och `results/meta/`.
- Regler och mall: `brand/regler.md` (regel 1–14), påståenden: `brand/claims.md`.
