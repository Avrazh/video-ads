# 038 – Den ska i tvätten (WEAR, viral)

**Status:** utkast (v3), 2026-12-25; se *V3* nedan. Drive UTKAST: `wear_den-ska-i-tvatten_v3.mp4` (19Q0PRulglUiE6eUzsXHfdShMplmPrnr8). V2 (godkänd av Creative Director, 6/10): `wear_den-ska-i-tvatten.mp4` (10UF9z73Y7rTEmqwy0IC5rbjA6USCXiXf). Avsnittet *V1* längre ned är det gamla manuset och byggs inte.

# V5 (gäller för Instagram) – rätt uttal av "Reset" på slutet (Avraz, 2026-12-28)

**Video:** `v5/reset-038-v5.mp4` (inte i git), 22,1 s, −15 LUFS. Drive `Redo att publicera`: `wear_den-ska-i-tvatten_v5-INSTAGRAM-rabattkod.mp4` (1pjG4lDDut46F6R1NDDRQx2XwgrG_l3IB). **Schemalagd** 2026-12-30 kl. 12.00 på Instagram; v3 samma tid på TikTok. Avraz skapar koden vid första kommentaren och skickar den själv. Bygg om: `python3 ads/038-den-ska-i-tvatten/v5/make.py && tools/hyperframes/render.sh ads/038-den-ska-i-tvatten/v5`.
Avraz hörde att "Reset" uttalades fel i slutet av v4 (ungefär "Räsett"). Slutet är inspelat igen med `Kommentera Ree-set, så får du tio procent rabatt.` Vokalen är mätt med Praat (formanter) mot de tre "Reset Wear" i v2:s inspelning: v4 F1/F2 ca 780/1950, v5 ca 370/2200, referensen ca 450/2200. Tal-till-text skilde inte på rätt och fel uttal. Allt annat som i v4 nedan.

# V4 (ersatt av v5) – Instagram-test med rabattkod (Avraz, 2026-12-28)

**Video:** `v4/reset-038-v4.mp4` (inte i git), 1080×1920, 22,2 s, −15 LUFS. Drive UTKAST: `wear_den-ska-i-tvatten_v4-INSTAGRAM-rabattkod.mp4` (1GHlbKbPRbW2sffGz1K7WXcysuqz-AsJK). Bygg om: `python3 ads/038-den-ska-i-tvatten/v4/make.py && tools/hyperframes/render.sh ads/038-den-ska-i-tvatten/v4`.

**Bara Instagram. TikTok använder v3.** Test: ger "Kommentera RESET, få 10 % rabatt" fler kommentarer och mätbara köp?
- **Skylt genom hela videon** (Avraz: tydlig och stor, hela tiden, eftersom många hoppar av tidigt): "Kommentera RESET / få 10 % rabatt". Pulserar när rösten säger det. Skylten är ett medvetet undantag från "texten följer rösten".
- **Nytt slut i rösten:** "Kommentera Reset, så får du tio procent rabatt." i stället för "Skicka till den du bråkar med. Beställ Reset Wear idag." Evelina, `eleven_v4`, speed 1,2, tagning 1 av 2; `turbo` hör hela videon rätt. Resten är v2:s inspelning.
- **Slutbild:** erbjudandet, "på valfri produkt · resetlabs.se" och garantin. Paketraden är borttagen, så att det bara finns ett erbjudande.
- Texterna i jeansdemon ligger under skylten, "deodorant för kläderna." under flaskan. Bilderna är som i v3.
- Ingen CD-granskning (Avraz bad om versionen i chatten).

**Innan den läggs ut:** koden ska finnas i butiken (förslag `RESET10`, 10 % på allt, bara för den här videon) och ha ett slutdatum som står i inläggstexten.
**Mät efter en vecka:** kommentarer, skickade koder, köp med koden, tittartid mot v3 på TikTok och andra Wear-videor på Instagram.

# V3 (gäller för TikTok) – ny jeansdemo (Avraz, 2026-12-25)

**Video:** `v3/reset-038-v3.mp4` (inte i git), 1080×1920, 21,7 s, −14,7 LUFS. Drive UTKAST: `wear_den-ska-i-tvatten_v3.mp4` (19Q0PRulglUiE6eUzsXHfdShMplmPrnr8). Ingen ny CD-granskning (Avraz bad om v3 i chatten). Bygg om: `python3 ads/038-den-ska-i-tvatten/v3/make.py && tools/hyperframes/render.sh ads/038-den-ska-i-tvatten/v3`.

Manus, röst (v2:s inspelning), tider, dragkampen (A) och tvätten (B) är oförändrade. Jeansdemon (8,3–16,9 s) är ny ur klippbanken 2026-12-25: samma jeans, samma person, samma rum. Visuellt index: Drive 1PLDVJhNVNAaz16KPJGLQCMmIdVX3fC7N. Den gamla demon (`avraz-wear-sprayar-jeans-motljus.mp4`) används inte.

| Tid (s) | Röst = text i bild | Klipp (sekund i källan) | Nivå |
|---|---|---|---|
| 8,3–9,7 | Ta jeans till exempel. | 005 0,0: grundaren hänger upp jeansen, flaskan syns inte (klippet något utdraget) | 1 |
| 9,7–11,4 | Spraya med Reset Wear, | 008 0,0: ansikte, flaskan i handen mot jeansen | 1 |
| 11,4–12,8 | deodorant för kläderna. | 007 1,5: flaskan med WEAR läsbart, jeansen bakom | 1 |
| 12,8–13,9 | Låt lufttorka. | 005 3,0 beskuret: bara jeansen, ingen hand eller dimma | 1 |
| 13,9–15,8 | Reset Wear tar bort dålig lukt | 008 1,8: lyfter benet och sprayar, ansikte | 1 |
| 15,8–16,9 | och fräschar upp. | 004 1,6 beskuret: tätt på jeanstyget, ingen hand | 1 |

Filer: `assets/video/footage/avraz-wear-…-20261225-{004,005,007,008}.mp4`. Alla fyra används för första gången. Kvar från tidigare: B (även i 036). A bara i 038.

**CD:s gärna-punkter (video runda 1):**
1. ✔ Ingen dimma eller hand under "Låt lufttorka".
2. ✔ Slutbilden: paket- och garantiraden 40 px (var 30), resetlabs.se 44 px.
3. ✔ Tydligare skillnad mellan utsnitten (helbild, ansikte, flasknärbild, tygnärbild).
4. Delvis: ansikte i demon och WEAR läsbart. ✘ Två ansikten i bråket och två röster (material saknas respektive rösten behålls).

**Betyg (eget, regler.md §7):** belöning 7 (egen demo med person och produkt, 8,3–16,9 s) · förväntan 7 (oförändrad) · hook 6 (oförändrad, bara händer och byxor) · delbarhet 5 (oförändrad) → **viralitetspotential 6/10**. Förtroendet är starkare än i v2 (grundaren i bild, WEAR på etiketten).

Bättre material vore: ett par med ansikten i dragkampen, och en sprayning på jeans med 20–30 cm avstånd (i 008 hålls flaskan närmare tyget).

# V2 (ersatt av v3; manus, mall och röst gäller fortfarande)

**Källa:** Avraz manus `2026-12-24_RESET-WEAR_Den-ska-i-tvätten_v2.pdf` (Drive 15PpLAypnxq293jE0OqK06b2c_1cp_7MJ, kopia i mappen).
**Röst:** Evelina (`kPdGSxhZAqy4bmPAf9iJ`) – enligt manuset. `eleven_v4`, speed 1,2, 2 tagningar, tagning 1 vald (utrop i hooken; tagning 2 hördes som en fråga). Kontrollerad med stable-ts (`turbo` rätt; `small` hörde "luckta"/"spräja"). `v2/röst.mp3`, Drive `12 Röster` 1mYvoPSYmI1uI2FeQR0DVfVH2mFNQXo-I.
**Video:** `v2/reset-038-v2.mp4` (inte i git), 1080×1920, 21,7 s, −14,7 LUFS. Bygg om: `python3 ads/038-den-ska-i-tvatten/v2/make.py && tools/hyperframes/render.sh ads/038-den-ska-i-tvatten/v2`.

## Koncept och mallen (ur manuset)
Dragkampen illustrerar tvättbråket. Först: smutsigt tvättas. Sedan tydligt nytt exempel ("Ta jeans till exempel.") med egna jeans och Reset Wear. Dragkampen kommer tillbaka vid delningsuppmaningen.

| Steg | Innehåll |
|---|---|
| Belöning | Igenkänning, humor och nytta: lukt och smuts hanteras olika |
| Förväntan | "Vem har rätt?" (3,9 s) – "Är det smutsigt?" – "Men luktar det bara?" (6,7 s) |
| Hook | Dragkampen från första bildrutan, "Den ska i tvätten!" |
| Delbarhet | "Skicka till den du bråkar med." |
| Förtroende | Riktig demo på egna jeans och garanti, ingen spelad reaktion |
| CTA | "Beställ Reset Wear idag.", resetlabs.se |

## Röstmanus
```
Den ska i tvätten! Nej, den är ju helt fin. Vem har rätt? Är det smutsigt? Tvätta. Men luktar det bara? Ta jeans till exempel. Spraya med Reset Wear, deodorant för kläderna. Låt lufttorka. Reset Wear tar bort dålig lukt och fräschar upp. Skicka till den du bråkar med. Beställ Reset Wear idag.
```

## Ordlista (riktiga tider) och klipp
A = `stock-tvatt-hander-drar-i-bruna-manchesterbyxor.mp4` (Pexels 7717008) · B = `stock-tvatt-hander-lagger-in-klader-stanger-luckan.mp4` (Pexels 4440711) · C = `avraz-wear-sprayar-jeans-motljus.mp4` (20261105_132230) · D = `ai-wear-flaska-ljus-bakgrund.png` (branding). Nivå 1 = som manuset beskriver.

| Tid (s) | Röst = text i bild | Klipp (sekund i källan) | Nivå |
|---|---|---|---|
| 0,0–1,6 | Den ska i tvätten! | A 3,2: hela dragkampen, båda sidor | 1 |
| 1,6–3,9 | Nej, den är ju helt fin. | A 15,3 tätt på händerna till vänster, vid "helt" (2,9) A 15,9 till höger | 1 |
| 3,9–4,9 | Vem har rätt? | A 9,0: helbild | 1 |
| 4,9–5,9 | Är det smutsigt? | B 0,45: händer lägger in tvätt | 1 |
| 5,9–6,7 | Tvätta. | B 2,85: luckan stängs | 1 |
| 6,7–8,3 | Men luktar det bara? | A 19,3: tätt på samma byxor | 1 |
| 8,3–9,7 | Ta jeans till exempel. | C 0,0: jeansen på ställningen före sprayen | 1 |
| 9,7–11,4 | Spraya med Reset Wear, | C 14,15: spray, etiketten mot bild | 1 |
| 11,4–12,8 | deodorant för kläderna. | C 5,0: tätt på flaska och dimma | 1 |
| 12,8–13,9 | Låt lufttorka. | C 8,3: ingen hand | 1 |
| 13,9–15,8 | Reset Wear tar bort dålig lukt | C 11,05: textilen nära, ingen hand | 1 |
| 15,8–16,9 | och fräschar upp. | C 9,3: annat utsnitt, ingen hand | 1 |
| 16,9–18,4 | Skicka till den du bråkar med. | A 12,9 och 13,75 | 1 |
| 18,4–21,7 | Beställ Reset Wear idag. | Slutbild: D, logga, "Tar bort dålig lukt och fräschar upp.", resetlabs.se, "Spara upp till 45 % med paket", 60 dagars garanti | 1 |

## Val i bygget
- Klippförslagen i manuset används rakt av (Avraz: för kontinuiteten). Inga nya personer, plagg eller miljöer; variationen är olika sekunder och utsnitt. Inga AI-klipp.
- B: manuset nämner den 3 s långa filen men anger 4,5 s. Den 4,5 s långa versionen av samma Pexels-tagning används, så att "Tvätta." får luckan som stängs.
- Återanvändning: C har använts i tre annonser förut (016, 032, 035), B i en (036).
- Jeansdemons texter ligger på väggen högst upp, annars täcker de flaskan.
- Slutbilden har även paketraden (standardslutbilden i `/bygg`), som manuset inte nämner.
- Etiketten i demon är kontrollerad: det är Wear-flaskan (ljus etikett, RESET-logga och rund stämpel, samma som i `avraz-wear-flaska-mot-kameran.mp4` och produktbilden). Ordet WEAR döljs av handen i demon och syns först på slutbilden.

## Betyg (regler.md §7)
- **Belöning 6/10:** tydlig nytta (tvätta det smutsiga, spraya det som luktar, 4,9–15,8 s), men ingen reaktion eller "efteråt" med en person.
- **Förväntan 7/10:** "Vem har rätt?" (3,9 s) och "Men luktar det bara?" (6,7 s) följer tätt. Svaret på vem som har rätt sägs aldrig rakt ut.
- **Hook 7/10:** rörelse och konflikt från första bildrutan. Inga ansikten, och mörka byxor mot grön fond känns som stockbild.
- **Delbarhet 6/10:** tydlig uppmaning (16,9 s), men dragkampen utan ansikten ger mindre "det är vi".
- **Viralitetspotential: 6/10.**
- Förtroende: riktig demo och garanti. CTA: tydlig.

Förbättringar: (1) ansikten eller ett riktigt par i dragkampen, (2) två röster för replikerna (en röst läser båda nu), (3) en demo där ordet WEAR syns på flaskan.

## Inläggstext (ur manuset)
"Den ska i tvätten!" "Nej, den är ju helt fin!" Vem är du hemma hos er? Reset Wear tar bort dålig lukt och fräschar upp. Tvätta när det är smutsigt, inte när det bara luktar. Länk i bion. #resetlabs #tvätt #parliv

---

# V1 (ersatt, byggs inte)

**Produkt:** Reset Wear · 100 ml · Fresh Laundry
**Annonsens namn:** Den ska i tvätten
**Målgrupp:** 45–65, par och sambor som är oense om när något ska tvättas.
**Vinkel:** Tvättbråket. En säger "den ska i tvätten", den andra "den är ju helt fin", och båda har rätt (inte smutsigt – luktar bara).
**Typ:** viral
**Status:** manus (2026-12-23). Ingen röst genererad.

## Koncept
Två händer drar i samma tröja vid tvättkorgen. "Den ska i tvätten!" – "Nej, den är ju helt fin." Frågan "Vem har rätt?" hänger kvar till slutet. Lösningen är tre enkla steg med Reset Wear, sedan luktar den skeptiska på tröjan och blir förvånad. Svaret kommer sist: båda hade rätt.

**Efteråt som säljer:** tröjan går på igen, båda är nöjda och bråket är över.

Berättarrösten läser båda replikerna, så paret behöver inte vara samma personer i alla klipp.

## Mallen
| Steg | Innehåll |
|---|---|
| 1. Belöning | **Igenkänning** (tvättbråket hemma), **underhållning** (dragkampen om tröjan, den förvånade minen) och **nytta** (häng upp, spraya, låt torka). Reset löser bråket. |
| 2. Förväntan | "Vem har rätt?" (ca 4 s) besvaras först vid ca 18 s. "Så här slutar bråket" (ca 7 s) lovar lösningen. |
| 3. Hook (0–3 s) | Dragkampen om tröjan från första bildrutan, text direkt: "Den ska i tvätten!" Inre mening: "Den är ju inte smutsig." |
| 4. Delbarhet | "Skicka till den du bråkar med." Den som delar säger något lättsamt om sig själv och sitt hem. I kommentarerna: vilken av de två är du? |
| 5. Förtroende | Den som ville tvätta luktar själv och ger sig. Ärligt slut: det smutsiga ska fortfarande tvättas. Slutbild med 60 dagars garanti. |
| 6. CTA | Röst: "Beställ Reset Wear idag." Text: resetlabs.se |

**Manusreglerna:** 1 (öppnar med problemet, fråga inom 4 s), 3 (löfte), 7 (tre steg, utan uppräkning), 9 (dragkampen), 11 (ny anledning var 3–5 s), 13 (efteråt), 14 (lov att dela om det egna hemmet). Saknas: 5 (inget tal), 6 (ingen grundare) och 8, för att hålla längden. Regel 2 (det tittaren redan försökt) bara genom maskinen som tröjan är på väg till.

## Varför just detta
- **Lärdom E01/E02:** en produkt (Wear), ett konkret plagg, tre enkla steg och "deodorant för kläderna".
- **Lärdom publiken:** 84 % av spend går till 45+, därför ett par i 50–60-årsåldern.
- **Målet uppmärksamhet:** ett bråk man känner igen ger kommentarer och delningar. `regler.md` §2 nämner just paret och hoodien som delningsutlösare.
- **Inte gjort:** idén "Paret som bråkar om hoodien" finns kvar i banken och hooken finns inte i registret. 036 (ensam vid maskinen) och 037 (resväskan) berättar något annat.

**Bortvalda förslag:**
- *Kemtvätt är inte torr* (kunskapshook om kavajen): bra "visste du", men svagare skäl att tagga någon och nära 004. Ca 7/10.
- *Strax före middagen* (klockan tickar, tröjan luktar): tydlig situation men nära 008. Ca 6,5/10.
- *Hoodie-experimentet:* kräver ett äkta blindtest och ligger nära 037:s tre dagar. Ca 6/10.

## Röstmanus (ElevenLabs)
**Röst:** Evelina (`kPdGSxhZAqy4bmPAf9iJ`) – kvinna, medelålder, lugn och tydlig. Passar 45+ och ett hemmabråk, och bryter av mot Peter i 036 och 037.

`eleven_v4` (annars `eleven_v3`), `language_code: sv`, stability 0.4, similarity_boost 0.75, style 0.1, speed 1.2. Genereras först när Avraz godkänt manuset.

```
Den ska i tvätten! Nej, den är ju helt fin. Vem har rätt? Inga fläckar, men den doftar inte fräscht. Så här slutar bråket. Häng upp den, spraya med Reset Wear, deodorant för kläderna, och låt torka. Reset Wear tar bort dålig lukt, och fräschar upp. Va, den doftar som nytvättat! Båda hade rätt. Tvätta när det är smutsigt, inte när det bara luktar. Skicka till den du bråkar med. Beställ Reset Wear idag.
```

Fonetisk reservrad: `spraya med Ri-sett Wär` · `Ri-sett Wär tar bort dålig lukt, och fräschar upp.` · `Beställ Ri-sett Wär idag.`

Vid tagningarna: välj den där "Nej, den är ju helt fin" låter som ett svar emot.

**Antal ord:** 74. Ca 31 s rå röst, ca **26–27 s** med kortade pauser. Video med slutbild: ca **29 s**.

## Ordlista
Tiderna är uppskattade från ordantalet och ersätts med röstens riktiga. Ingen flaska i bild före "spraya". Texten i bild är ordagrant som rösten.

| Tid (s) | Röst | Bild: måste | Bild: gärna | Text i bild |
|---|---|---|---|---|
| 0,0–1,4 | Den ska i tvätten! | Ett plagg på väg till tvätten, i rörelse | Två händer drar i samma stickade tröja över tvättkorgen | Den ska i tvätten! |
| 1,4–3,6 | Nej, den är ju helt fin. | Någon håller kvar plagget eller tar tillbaka det | Den andra i paret, 50–60 år, trycker tröjan mot sig och skakar på huvudet | Nej, den är ju helt fin. |
| 3,6–4,6 | Vem har rätt? | Två personer som är oense | Paret ser på varandra, roat irriterade | Vem har rätt? |
| 4,6–5,3 | Inga fläckar, | Plagget nära, utan fläckar | Händer breder ut tröjan i dagsljus | Inga fläckar, |
| 5,3–7,1 | men den doftar inte fräscht. | Någon luktar på plagget | Lätt rynkad näsa | men den doftar inte fräscht. |
| 7,1–8,5 | Så här slutar bråket. | Plagget lyfts bort från tvätten | Tröjan tas upp ur korgen | Så här slutar bråket. |
| 8,5–9,6 | Häng upp den, | Plagget hängs upp | Galge på dörr eller klädställning | Häng upp den, |
| 9,6–11,0 | spraya med Reset Wear, | Reset Wear sprayas på plagget | Etiketten tydlig | spraya med Reset Wear, |
| 11,0–12,1 | deodorant för kläderna, | Flaskan Reset Wear mot plagget | Närbild på dimman | deodorant för kläderna, |
| 12,1–13,2 | och låt torka. | Plagget hänger orört | Ljuset har ändrats, tiden har gått | och låt torka. |
| 13,2–15,3 | Reset Wear tar bort dålig lukt, | Flaskan och plagget | Spray i motljus | Reset Wear tar bort dålig lukt, |
| 15,3–16,4 | och fräschar upp. | Nöjd min eller fräscht plagg, ingen grimas | Tröjan tas ner och skakas ut | och fräschar upp. |
| 16,4–18,2 | Va, den doftar som nytvättat! | Någon luktar på plagget och blir positivt förvånad | Den som ville tvätta, ögonbrynen upp | Va, den doftar som nytvättat! |
| 18,2–19,3 | Båda hade rätt. | Två personer som är sams | Paret skrattar, en har tröjan på sig | Båda hade rätt. |
| 19,3–21,1 | Tvätta när det är smutsigt, | Något smutsigt läggs i tvätten | Plagg med synlig fläck in i maskinen | Tvätta när det är smutsigt, |
| 21,1–22,9 | inte när det bara luktar. | Plagget används eller hängs tillbaka | Tröjan på, på väg ut eller i soffan | inte när det bara luktar. |
| 22,9–25,0 | Skicka till den du bråkar med. | Par eller sambor, eller en mobil som delar | En visar mobilen för den andra, båda skrattar | Skicka till den du bråkar med. |
| 25,0–26,4 (slutbild till ca 29) | Beställ Reset Wear idag. | Slutbild med Wear-flaskan, tydlig etikett | Ljus bakgrund | Beställ Reset Wear idag. + logga, "Tar bort dålig lukt och fräschar upp.", "Spara upp till 45 % med paket", "Beställ på resetlabs.se", "60 dagars pengarna-tillbaka-garanti" |

## Uppskattat betyg
Belöning 7 · förväntan 7 · hook 8 · delbarhet 8 → **7,5/10**.

Det som kan höja: ett äkta par som filmar dragkampen och den riktiga reaktionen, och en andra hookversion som börjar på den förvånade minen.

## Inläggstext
```
"Den ska i tvätten!" "Nej, den är ju helt fin." 😅
Reset Wear tar bort dålig lukt och fräschar upp.
Vem är du hemma hos er? Tagga den andra 👇
Länk i bion 👆

#resetlabs #tvättamindre #tvätt #parliv #lifehack
```

## Förslag till banken
**Används:** problem "Fina plagget åker i maskinen av ren vana" · vinklarna "Inte smutsigt – luktar bara", "Deodorant för kläderna" (som etikett) och "Humor" · idén "Paret som bråkar om hoodien" (kan tas bort ur avsnitt 4) · hooken "Den här ska tvättas. – Den är ju HELT fin!" (omskriven).

**Nya förslag:**
- Problem (Wear): "Vi är oense om plagget ska tvättas." Inre mening: "Den är ju helt fin!"
- Vinkel: "Tvättbråket" – två sidor, båda har rätt.
- Delningsutlösare: "Skicka till den du bråkar med."

## Creative Director – manus runda 1 (2026-12-23)
**Beslut:** godkänt för Avraz
**Betyg:** belöning 7 · förväntan 7 · hook 7 · delbarhet 8 → **7/10**

Inga brott mot förbuden. Effektmeningen är ordagrann, flaskan kommer först vid "spraya", och kombinationen finns inte i registret.

**Reaktionen "Va, den doftar som nytvättat!"** håller som påstående. Det är den formulering `CLAUDE.md` tillåter för Wear, "som" finns med, och den kommer efter spray och torkning. Den gäller som spelad scen under dessa villkor:
- Ordalydelsen ändras inte, varken i röst eller text ("nytvättad", "ren" eller "helt fräsch igen" får inte förekomma).
- Scenen presenteras inte som test eller kundomdöme: inga tillägg som "äkta reaktion", "blindtest", namn, citattecken med avsändare eller stjärnor. Är klippet AI märks det vid publicering.

**Att ta med i bygget (inga revisionskrav):**
1. 0–3,6 s – båda replikerna läses av samma röst. Välj en tagning med tydlig kontrast och byt bild och text exakt på "Nej", annars hörs inte att det är två som bråkar.
2. 0–3 s – dragkampen står som "gärna" men bär hooken. Prioritera den, helst med ansikte; minst ska någon hålla emot i bild före 3 s (regel 13).
3. 7,1 s – löftet "Så här slutar bråket" kommer efter 5 s (regel 3). Godtas, frågan ställs redan vid 3,6 s. Korta pauserna före det.
4. 16,4–18,2 s – tröjan ska vara samma eller lika som den som hängdes upp, och minen positiv utan grimas först.

## Creative Director – video runda 1 (2026-12-25)
**Beslut:** godkänt för Avraz (v2, `v2/reset-038-v2.mp4`). Ingen revision, ingen ny version.
**Betyg:** belöning 6 · förväntan 7 · hook 6 · delbarhet 5 → **6/10**

Kontrollerat: inga brott mot förbuden, texten följer rösten ordagrant (stable-ts `turbo`), ingen flaska före "Spraya", text inom säkra ytor, −14,7 LUFS. Bilden visar det rösten säger. Klippförslagen i manuset är följda; återanvändningen inom videon är avsiktlig (Avraz).

- **Belöning 6:** tydlig nytta (smutsigt tvättas, 4,9–6,7 s; spray och lufttorka, 9,7–13,9 s), men inget "efteråt" med en människa.
- **Förväntan 7:** "Vem har rätt?" (3,9 s) och "Men luktar det bara?" (6,7 s) följer tätt. Vem som hade rätt sägs aldrig.
- **Hook 6:** dragkamp och konflikt från första bildrutan, men bara händer och byxor. Ser ut som stockfilm.
- **Delbarhet 5:** "Skicka till den du bråkar med" (16,9 s) är tydlig, men utan ansikten är det svårare att se sig själv i bråket.
- Förtroende: egen demo och garanti. CTA: tydlig, men de små raderna på slutbilden går knappt att läsa i mobilen.

**Om det blir en v3 (gärna, inga krav):**
1. 12,8–13,9 s: dimman sprutar fortfarande in från höger under "Låt lufttorka". Ta C från ca 19,1 s (ingen hand, ingen dimma).
2. 18,4–21,7 s: garanti- och paketraden minst 40 px (nu 30 px).
3. 8,3–16,9 s: jeansdemon är videons längsta stillastående del (8,6 s, samma vinkel). Tydligare skillnad mellan utsnitten.
4. Bättre material för en senare video: två ansikten i bråket, två röster för replikerna och en demo där ordet WEAR syns.

## Status 2026-12-31
Publicerad 30 dec 12.00 (v5 Instagram, v3 TikTok); båda filerna flyttade till `3 Organiskt – publicerat` 31 dec.
