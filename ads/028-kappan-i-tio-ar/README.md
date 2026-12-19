# 028 Kappan i tio år

**Typ:** köpannons (lättade regler, test) · **Produkt:** WEAR · **Vinkel:** Trybe V12 / V02 (deodorant för kläderna) · **Verktyg:** Hyperframes (animerad typografi) · Ingen röst i v1 – trendande ljud läggs på i appen, Malin-röst kan läggas till i v2.

Kund: kvinna 45–64 som köper kvalitet. Inre mening: "Kappan luktar middag och buss igen – jag vill inte tvätta sönder den." Lov att skryta (regel 14): "samma kappa i tio år".

| Steg | Innehåll |
|---|---|
| Hook | "Samma kappa. I tio år." – identitet att skryta med |
| Fråga 2 direkt | "Men när den luktar? Mat. Rök. Bussen." |
| Det tittaren försökt | Tvätta? Kemtvätt? Frysen? Doftspray? – överstrukna |
| Avslöjande | "Hennes hemlighet: DEODORANT för kläderna." + "Samma ämne som i deodoranter." |
| Ritual | Spraya. Häng. Klart. |
| Efteråt | "Redo. Tio år till." |
| Förtroende | "Behåll flaskan. Gillar du den inte – pengarna tillbaka inom 60 dagar." |
| CTA | Slutbild: Deodorant för dina kläder · RESET WEAR · Beställ på resetlabs.se |
| Delning (beskrivning) | "Skicka till någon som har en kappa hen aldrig skulle ge bort 🧥" |

## v1 (27,2 s)
`index.html` (Hyperframes) + `assets.txt`. Bygg: `tools/hyperframes/render.sh ads/028-kappan-i-tio-ar/v1`.
Klipp: kvinna med kappa (fri), kvinna i vinterjacka (stock), AI-kvinna luktar på ärmen, AI tvättmaskin, AI ullpartiklar, Wear-flaskan (Avraz hand), AI-kvinna sprayar i hallen.

## v2 (31,5 s) – med röst
Röst: ElevenLabs **Elise** (`assets/audio/voiceover/reset-028-kappan-elise.mp3`), 18 % snabbare, fraser via silencedetect + tal-till-text. "I tio år" → **"i flera år"** (Avraz). Texten i bild följer rösten ordagrant. Nya stockklipp från Pexels (Inkorgen 2026-12-18).
Bygg: `python3 ads/028-kappan-i-tio-ar/v2/make.py && tools/hyperframes/render.sh ads/028-kappan-i-tio-ar/v2`.

| Tid | Bild | Röst = text |
|---|---|---|
| 0–4,0 | Kvinna i grön kappa i stan, stolt | Det finns något speciellt med folk som har samma kappa… i flera år. |
| 4,0–7,2 | Kvinna med näsan i tröjan → granskar rutig kavaj | Men vad gör de när den luktar mat… rök… bussen? |
| 7,2–14,0 | Stortvätteri: tvättsäckar, tvättvagn | Tvätta? Det sliter. Kemtvätt? Dyrt. Frysen? Lukten sitter kvar. Doftspray? Den döljer bara. (överstrukna) |
| 14,0–16,8 | Kvinna väljer brun kappa | Hennes hemlighet: en deodorant… för kläderna. |
| 16,8–21,4 | Wear-flaskan i närbild | Samma typ av ämne som i deodoranter. Det binder lukten, i stället för att parfymera över den. |
| 21,4–23,2 | Kvinna sprayar i hallen (AI) | Spraya. Häng. Klart. |
| 23,2–25,4 | Kvinna i svart kappa på stadsgata | Och kappan är redo igen. Flera år till. |
| 25,4–28,3 | Person i vit kappa över torget | Gillar du den inte? Behåll flaskan, och få pengarna tillbaka. |
| 28,3–31,5 | Slutbild | Beställ Reset Wear idag. |

## v3 (31,5 s)
Som v2 men hemmaklippen bortbytta (Avraz: sämre kvalitet, hänger inte ihop): "Samma typ av ämne som i deodoranter…" = AI-makro med lysande partiklar i ullen; "Spraya. Häng. Klart." = tre AI-bilder i takt med orden (hand sprayar Wear, kavaj på krok, klädhängare). Bygg: `python3 ads/028-kappan-i-tio-ar/v3/make.py && tools/hyperframes/render.sh ads/028-kappan-i-tio-ar/v3`.

## v4 (32,6 s) – paket-CTA
Som v3, men sista raden byts mot "Beställ Reset Wear i paket idag, och spara upp till 45 procent." (Elise, ny tagning `reset-028-kappan-elise-v2-paket.mp3`, bara sista raden används). Slutbilden: "Wear ingår i alla paket – spara upp till 45 %" (Full set = 45 % enligt hemsidan, bekräftat av Avraz 2026-12-19). Testa mot v3 i Meta: ger paket-CTA fler eller färre köp?
