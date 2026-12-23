# Effekter på en filmad person

Tar ett klipp där en person står framför kameran, friläggar personen och lägger grafik bakom och framför. Exempel: `exempel.yaml` (Avraz prov 2026-12-23).

```bash
python3 tools/effekter/effekter.py plan.yaml --prov 1.6 5 8.9   # stillbilder först
python3 tools/effekter/effekter.py plan.yaml                    # hela videon
```

Första körningen friläggar klippet (ca 0,25 s per bild) och sparar det i `~/.cache/reset-effekter`. Därefter går ändringar i planen fort.

## Så gör du
1. Gör ett kontaktark med tider och hitta gesterna (armen upp, svep, knäpp). Pratar personen: ta ordtiderna med stable-ts.
2. Kopiera `exempel.yaml` och lägg effekternas `fran` på gesterna eller orden. Alla tider är sekunder i **originalklippet**.
3. Kör `--prov` med några tider, titta, justera. Rendera sedan allt och granska med kontaktark.

## Effekter
Gemensamt: `fran`, `till` (utelämnas = till slutet). Ordningen i listan är lagerordningen.

| `typ` | Vad | Fält |
|---|---|---|
| `ord_bakom` | stort ord bakom huvudet, följer huvudets höjd | `text` (högst ca 8 tecken), `hojd`, `bredd`, `y` (låser höjden) |
| `karusell` | videor som spelas och skrollar framför personen | `klipp` (namn i `assets/video/footage`), `y`, `fart` |
| `videovagg` | vägg av videor som rullar bakom personen | `klipp` |
| `farg` | bakgrunden blir en färg, växer från en punkt | `farg`, `centrum` |
| `skylt` | skylt runt halsen, kan vändas | `fram`, `bak`, `vand` (tid), `x`, `y` (halsens läge) |
| `bokstaver` | videon syns inuti stora bokstäver | `rader` (max 2), `undertext`, `y` |

Hela planen: `start`, `slut`, `slowmotion`, `farger` (`ljus`, `mork`, `bak`), `ljud` (`original`, `svisch`). Undertexter till tal ingår inte.

## Filmningen
Stående, stativ, samma avstånd hela tiden. Kläder som skiljer sig från bakgrunden och ljus bakom personen – snabba händer mot mörk bakgrund ger suddig kant. Luft ovanför huvudet.
