# 021 – Ta. Använd. Häng tillbaka. (minimalistisk loop)

**Koncept (Avraz):** bara ett klipp, ingen röst, ingen text utom loggan. En tröja hänger ensam på en vit klädställning → en man tar den och går ut → tom ställning med Reset-loggan och "Ta. Använd. Häng tillbaka." → samma klipp baklänges: han kommer tillbaka och hänger upp tröjan → loopar sömlöst till början.

| Steg | Innehåll |
|---|---|
| Belöning | Estetik + en idé: kläder som används och hängs tillbaka i stället för att hamna i tvätten |
| Förväntan | Vad händer med tröjan? – svaret kommer när han hänger tillbaka den |
| Hook | Ensam tröja på ställningen, rörelse inom 1 s (han kommer in) |
| Delbarhet | Loopen – folk tittar flera gånger; minimalistisk, delbar estetik |
| Förtroende/CTA | Loggan + resetlabs.se på den tomma ställningen |

Byggs med eget skript (baklänges-delen stöds inte av `build_ad.py`): `python3 ads/021-ta-anvand-hang-tillbaka/v1/bygg.py`.

## v1 (13,3 s)
Framåt 1,15×, loggan 2,6 s på tom ställning (tonas in/ut), baklänges 1,35× ("spola tillbaka"). 25 fps, inget ljud (trendande ljud läggs på i appen).

## v2 (13,3 s)
Loggan + "Ta. Använd. Häng tillbaka." tonas in på den tomma ställningen och ligger kvar till slutet (även när han hänger tillbaka tröjan). Loggan flyttad högre upp (9 % från toppen) så den inte krockar med hans huvud. `python3 ads/021-ta-anvand-hang-tillbaka/v2/bygg.py`

## v3 (13,0 s)
Inga baklängessteg: efter loggan hård klipp till honom stående vid ställningen – bara handrörelsen baklänges (klippet 5,3–7,6 s), så han hänger upp tröjan – sedan 0,5 s övertoning till tröjan ensam (som om han gått). Loggan ligger kvar till slutet. `python3 ads/021-ta-anvand-hang-tillbaka/v3/bygg.py`
