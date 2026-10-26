# video-ads – instruktioner för Claude

Repot används för att ta fram videoannonser för RESET tillsammans med Avraz. Kommunicera på svenska.

## Målet
**Skapa videor som kan gå viralt** – det är när en video sprids som RESET säljer. Varje beslut (hook, manus, klippning, ljud, längd) ska bedömas efter: *stannar folk, tittar de klart, delar/taggar/kommenterar de?*

**Planera varje video baklänges – från belöningen (Avraz + brodern):**
1. **Belöning** – vad ska tittaren uppleva? (chock, aha, skratt, ett tips). Belöningen är värdet: det tittaren får ut *även om hen aldrig köper* (test: "var de här sekunderna värda det?"). Fyra sorter: **igenkänning** ("det där är jag"), **kunskap** ("det visste jag inte"), **nytta/tips** ("det ska jag testa"), **underhållning** (humor, chock, spänning). Att bara visa problemet är uppbyggnad, inte belöning. Bäst: minst två sorter, t.ex. igenkänning + tips.
2. **Förväntan** – vad får dem att vilja nå dit? En öppen fråga i början som besvaras först i slutet ("vänta…", "vad kom ut?", "vilken sko har jag sprejat?"). Håller kvar folk → tittartid.
3. **Hook (0–3 s)** – vad får dem att sluta scrolla? Rörelse + nyfikenhet/igenkänning, text från första bildrutan.
4. **Delbarhet** – vem skickar man den till, och varför? ("tagga din sambo", "visste du det här?!", något att säga emot). Kan vi inte svara är idén inte färdig.
5. **Förtroende** – lukt syns inte, så beviset måste vara: en reaktion (någon luktar och blir förvånad), ett blindtest, grundaren i bild, sanna fakta (vattenhalt, Made in Sweden) eller 60 dagars pengarna-tillbaka-garanti.
6. **CTA** – slutbild med resetlabs.se, "Länk i bion 👆" i beskrivningen, kod/knapp i annonser.

**Videons ordning (framlänges):** hook → förväntan → belöning → förtroende → CTA. Kontrollera alltid manus och klipp mot alla sex punkterna.

**Analysera en video (Avraz mall) – alltid så här när en video ska bedömas:**
Titta igenom hela videon bild för bild (kontaktark + tider) och betygsätt viralitetspotentialen efter hur väl den följer strukturen:

| Pelare | Fråga | Betyg |
|---|---|---|
| **Belöning** | Vad ska tittaren uppleva – och levererar *Reset* det (inte någon annan sak i bild)? | x/10 |
| **Förväntan** | Vad får dem att vilja nå dit – håller den öppna frågan hela vägen? | x/10 |
| **Hook** | Vad får dem att sluta scrolla – kommer den starkaste bilden först? | x/10 |
| **Delbarhet** | Vad får dem att skicka den vidare – finns en utlösare ("tagga…", "det där är du")? | x/10 |

- Varje betyg med ett konkret **varför** (med tider i sekunder).
- Avsluta med **Viralitetspotential: x/10** (helhetsbedömning, inte medelvärde) och de 3–5 viktigaste förbättringarna.
- Notera separat (påverkar försäljning, inte viralitet): förtroende (bevis/reaktion/garanti) och CTA.
- Var ärlig: hitta kärnproblemet först (t.ex. 012 – belöningen visade *smuts*, men HOME tar bort *lukt*).

Principer:
- **Hooken avgör allt** – rörelse + nyfikenhet/igenkänning inom 0,5 s. Text i bild från första bildrutan.
- **Igenkänning, humor eller överraskning** före produktinfo. Produkten är lösningen, inte huvudpersonen.
- **Kort och snabbt** – 7–20 s, ny bild/text var 1–3 s, inga döda sekunder. Slutet får gärna loopa mot början.
- **Fungerar utan ljud** (text) men blir bättre med ljud (röst, trendande ljud organiskt).
- **Ge folk ett skäl att dela:** "tagga någon som…", något att säga emot, en igenkänning.
- **Volym och test slår perfektion:** flera hook-varianter per idé, mät hook rate (3 s-visningar), tittartid och delningar, gör mer av det som vinner (`results/log.md`).
- Viralitet kan inte garanteras – öka oddsen genom många skott och snabb iteration.

## Läs först
- `brand/brief.md` – produkter, priser, målgrupper, ton
- `brand/claims.md` – tillåtna och förbjudna påståenden (följ alltid)
- `brand/hooks.md` – hook-bank
- `brand/beskrivningar.md` – allmän TikTok/Reels-beskrivning, hashtags och profiltext
- `brand/strategi.md` – kärninsikten och den virala strategin (belöning, förväntan, hook, delbarhet)
- `brand/ideer.md` – idébank: godkända idéer som inte är inspelade än
- `results/log.md` – vad som fungerat

## Google Drive – Avraz material
- Mapp **branding**: https://drive.google.com/drive/folders/1BRJWZUcjb-Fqc3NvjX2t5-NYPbmcPNBI (delad med länk)
  - `video/` (1cfbd_VXVNYvcMVURBUzO0z65lXakc1Au) – nya klipp och annonser hamnar här
  - `bilder/original` (1GGVuzi_lIo_5UCJqgmqQplBF3kZJzNJj), `bilder/generated` (14vnXuDU0CCBtTZr6wnwktAos3wY2WvOw)
  - `Priser` (Google Doc), `A DEODORANT FOR FABRIC`, `Gammalt` (etiketter)
- Lista filer: Drive-verktyget `search_files` med `parentId = '<mapp-id>'`, eller
  `curl -sL "https://drive.google.com/embeddedfolderview?id=<mapp-id>"` och plocka `/file/d/<id>`.
- Ladda ner: `curl -sL -o fil "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"`
- Importerat hittills: se `assets/KATALOG.md`. Importera bara det som används; komprimera (bilder max 1920 px, jpg q88).

## Arbetsflöde
- Nytt material i `assets/inbox/`: titta på det, flytta till rätt mapp under `assets/` med namn enligt README, och notera vad det är.
- Ny annons: kopiera `ads/_mall/` till `ads/NNN-kort-namn/` (nästa lediga nummer). Fyll i README.md (koncept, hook, målgrupp) och skapa `v1/ad.yaml`.
- Bygg: `python3 tools/build_ad.py ads/NNN-.../vX/ad.yaml` (se `tools/README.md`). Granska med en contact sheet (ffmpeg tile) innan leverans: text och logga får inte täcka ansikten eller produkten – flytta med `style: {text_y: ..., watermark: false}` per scen.
- Nya versioner = ny mapp `vX`, ändra aldrig en levererad version.
- Uppdatera hook-banken och `results/log.md` när något testas.
- Stora filer: max ~50 MB per fil i git. Komprimera källvideor vid behov (H.264, 1080p).

## Produktionsflöde
1. **Claude** skriver koncept, inspelningslista med prompter (Seedream-startbild + videorörelse) och ElevenLabs-manus i `ads/NNN-.../README.md`.
2. **Avraz** genererar i OpenArt (Seedream för startbild → videomodell för rörelse) och röst i ElevenLabs manuellt, laddar upp i Drive `video/`.
3. **Claude** hämtar, sorterar in i `assets/`, klipper, lägger text, röst och slutbild.

Riktlinjer för AI-klipp (ge dessa till Avraz i promptlistorna):
- 9:16, minst 720p (helst 1080p), 5–10 s, en händelse per klipp, lugn kamera.
- Flaskan med tydlig RESET-etikett i startbilden (använd produktbild som referens) – annars hittar AI:n på en egen flaska.
- Ingen text i genererade bilder/videor – Claude lägger all text.
- 2–3 varianter per scen. Undvik att händer vrider/greppar om flaskan.

ElevenLabs-manus: skriv som **talspråk** (kommatecken och "…" i stället för punkt efter varje ord, hela meningar), utan pris och utan webbadress. Använd få eller inga `<break>`-taggar – Claude kortar/förlänger pauserna i klippningen (`voiceover_parts`). Korta hackiga fraser och långa pauser gör rösten robotisk.
- Föreslå inställningar: hastighet 1,0–1,05, stabilitet 40–45, likhet 75, stil 0–15. Mest naturligt: Avraz läser in texten själv och kör den genom ElevenLabs Voice Changer.
- **Produktnamn ska uttalas på engelska** (Reset, Move, Wear, Night, Home). Skriv dem aldrig i versaler (kan läsas bokstav för bokstav).
  Avraz vill ha namnet **inne i meningen**, t.ex. `Reset tar bort dålig lukt – och fräschar upp.` Ge en fonetisk reservrad (`Ri-sett tar bort …` / `Ri-sett Moov …`) att generera om ifall uttalet blir svenskt.
  Sista utväg: separat engelsk tagning (`Reset.`) med samma röst som Claude klipper in.

## Avraz regler för annonser
- **Inga riktiga foton** på produkten – använd bara genererade (AI) bilder, de ser mer professionella ut.
- **Inget pris i videon** – varken i bild eller voiceover.
- **Voiceover ska inte läsa upp webbadressen** – den står bara i text på slutbilden.
- **Effekten formuleras alltid "Tar bort dålig lukt och fräschar upp."** (RESET tar bort lukt *och* ger fräsch doft) – i röst t.ex. "Reset tar bort dålig lukt – och fräschar upp." Aldrig "Neutraliserar lukten. Maskerar den inte."
- **Ingen "Don't wash. Just reset." i svenska annonser** (låter konstigt på svenska) – avsluta på svenska, t.ex. "Tar bort dålig lukt och fräschar upp." i slutbilden.
- **Aldrig ljudeffekter i videorna** (Avraz) – använd inte `audio.sfx`, inte heller i videor utan röst. Ljudet är rösten; trendande ljud läggs på i appen.
- **Miljövinkeln är OK** – formulera konkret: färre tvättar sparar vatten, el, tid och slitage. Aldrig generiska miljöord ("miljövänlig", "bättre för miljön", "hållbar") – se `brand/claims.md`.
- **Andra varumärken (t.ex. Nike) får synas i bild** – OK enligt Avraz. Påminn bara om att *betalda* annonser kan nekas av Meta/TikTok när tredjepartsloggor syns tydligt.
- **Början ska ge sammanhang** för den som inte känner till grejen (t.ex. *varför* folk häller bikarbonat i skorna) – utan att tappa tempo.

## Teknik och begränsningar
- Format 9:16 1080×1920 standard; även 4:5, 1:1, 16:9. Text inom säkra ytor (ca 13–60 % av höjden).
- Ljud normaliseras till ca −14 till −16 LUFS.
- Claude kan inte höra ljud: be om manus/transkription; använd silencedetect för att hitta fraser och tajma bilder.
- Claude kan inte generera realistiska filmade scener, röst eller musik – be om klipp, ElevenLabs-filer och musik.
