# 013 – Svett luktar inte (MOVE, kunskapshook)

| | |
|---|---|
| **Status** | **v2 klar att publicera** (v1 = utkast med otillåten röstrad, publicera inte) |
| **Produkt** | MOVE |
| **Format** | 9:16, 22,6 s (20 s + slutbild) |
| **Material** | Avraz animation (Gemini, 1280×720, beskuren och lagd på suddig bakgrund) + ElevenLabs-röst |

## Planen (baklänges)
| Steg | Innehåll |
|---|---|
| Belöning | Kunskap: "Det är bakteriernas bajs som luktar?!" + förståelse för varför MOVE fungerar |
| Förväntan | "Men vad luktar då?" |
| Hook | "Visste du att svett inte luktar?" + gullig bakterie |
| Delbarhet | "Visste du det här?!" – udda fakta och "bajs" gör den rolig att skicka vidare |
| Förtroende | Förklaringen + 60 dagars garanti på slutbilden |
| CTA | Slutbild MOVE · resetlabs.se |

## ⚠️ Rösten måste ändras (12,4–20,2 s)
Nuvarande: *"Reset har en molekyl som tar bort avföringen helt och deaktiverar bakterier så de inte gör nummer två igen."*
→ påstår att Reset påverkar bakterier och "helt" – förbjudet enligt `brand/claims.md`.
Ersätt med (ElevenLabs, samma röst och inställningar):
```
Reset har en luktbindare som fångar luktämnena… så den tar bort dålig lukt – och fräschar upp.
```
Reservrad om uttalet blir svenskt: `Ri-sett har en luktbindare…`

## Klippschema v1
| Tid | Animation | Text |
|---|---|---|
| 0–2,3 | Svettdroppen | Visste du att svett inte luktar? |
| 2,3–5,7 | Bakterien äter droppen | En bakterie som älskar svett… |
| 5,7–9,3 | Bakterien gör sitt | Det är inte svetten som luktar… |
| 9,3–12,3 | Bajs + luktmoln | …det är bakteriernas bajs! |
| 12,3–16,3 | Reset-molekylen kommer och städar | Reset har en luktbindare som fångar luktämnena… |
| 16,3–20,0 | Allt fräscht, bakterien glad | Tar bort dålig lukt och fräschar upp. |
| 20,0–22,6 | Slutbild MOVE | 60 dagars garanti · resetlabs.se |

Underlag att bekräfta: att Polyfix ZRC fungerar genom att binda luktämnen (TODO i `claims.md`).

## v2 (2026-10-27) – klar
- Ny röst: ElevenLabs Peter med godkänt manus (`assets/audio/voiceover/reset-013-svett-bakterie-peter.mp3`, 20,4 s):
  "Visste du att svett faktiskt inte luktar? Det här är en bakterie… och den älskar svett. Den äter upp svetten… och sen gör den nummer två. Det är bakteriernas bajs som luktar. Reset Move har en luktbindare som fångar luktämnena… så den tar bort dålig lukt – och fräschar upp."
- Animationen tidsjusterad efter rösten (början saktad) så att "nummer två" landar när bajset dyker upp.
- Undertexter ordagrant efter rösten.
- Ny minimalistisk, stillastående slutbild (`endcard.style: minimal`) – den gamla inzoomningen skakade.

| Tid | Animation | Text |
|---|---|---|
| 0–3,5 | Svettdroppen | Visste du att svett faktiskt inte luktar? |
| 3,5–7,3 | Bakterien äter | Det här är en bakterie… och den älskar svett. |
| 7,3–11,0 | Bakterien lyser, går, bajsar | Den äter upp svetten… och sen gör den nummer två. |
| 11,0–13,6 | Luktmolnen | Det är bakteriernas bajs som luktar! |
| 13,6–17,4 | Reset-molekylen städar | Reset Move har en luktbindare som fångar luktämnena… |
| 17,4–20,4 | Fräscht, glad bakterie | …så den tar bort dålig lukt och fräschar upp. |
| 20,4–23,2 | Slutbild (ljus, minimal) | Tar bort dålig lukt och fräschar upp. · resetlabs.se · 60 dagars garanti |
