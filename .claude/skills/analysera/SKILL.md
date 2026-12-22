---
name: analysera
description: Betygsätt en RESET-video (egen, från en kreatör eller en referens) enligt Avraz analysmall – belöning, förväntan, hook och delbarhet x/10 med tider, viralitetspotential och de viktigaste förbättringarna. Använd när Avraz ber om betyg, analys eller feedback på en video.
---

# /analysera – Avraz analysmall

Läs `brand/regler.md` §1–§4 och §7. Förbuden står i `CLAUDE.md`. Svara på svenska.

## Steg
0. **Vilken typ?** (`regler.md` §1b) *Viral* → hela analysmallen nedan. *Varumärke/flöde* → bedöm i stället: hur den ser ut i flödet (estetik, ren typografi, kvalitet), att budskapet och formuleringarna är rätt, och om loggan/CTA syns – betyg x/10 för "flödesvärde", ingen viralitetspoäng.
1. **Hämta videon** (Drive-länk eller fil i repot) till scratchpad. `ffprobe` för längd/format.
2. **Titta bild för bild:** kontaktark med tider, t.ex.
   `ffmpeg -i v.mp4 -vf "fps=2,scale=180:320,drawtext=text='%{pts\:hms}':fontcolor=yellow:fontsize=16:x=4:y=4,tile=10x6" -frames:v 1 ark.jpg`
   och läs det. Finns röst: be om manus/transkription eller dela med silencedetect.
3. **Hitta kärnproblemet först** (t.ex. att belöningen inte levereras av Reset, att hooken är statisk, att videon är för lång).
4. **Betygsätt** i tabellen:

   | Pelare | Betyg | Varför (med tider i sekunder) |
   |---|---|---|
   | Belöning | x/10 | Vad upplever tittaren – och levererar *Reset* det? Säljs ett "efteråt" (regel 13) eller bara en produkt? |
   | Förväntan | x/10 | Finns en öppen fråga, och håller den hela vägen? Öppnas fråga 2 direkt när fråga 1 besvaras? |
   | Hook | x/10 | Rörelse + text inom 0,5 s, starkaste bilden först? Säger den tittarens inre mening? |
   | Delbarhet | x/10 | Finns en utlösare? Ger den tittaren lov att skryta (regel 14)? |

5. **Viralitetspotential: x/10** – helhetsbedömning, inte medelvärde.
6. **De 3–5 viktigaste förbättringarna**, konkreta och i prioritetsordning.
7. **Separat:** förtroende och CTA (påverkar försäljning), samt regelbrott mot förbuden i `CLAUDE.md` (t.ex. hälsopåståenden, fel effektformulering, rättigheter till klipp).
8. Var ärlig och kort. Erbjud att bygga en förbättrad version (`/bygg`).
