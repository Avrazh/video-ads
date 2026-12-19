# 030 – Loppis kommer från ordet loppor (Wear, viral)

**Koncept:** en kul fakta som hook ("Loppis kommer från ordet loppor. Men varför?"), kort historia från 1800-talets Paris i sepia/arkivfilm, sedan fråga två: "en sak följer fortfarande med dina Vinted-fynd… förra ägarens lukt." Reset Wear löser det.
**Format:** talking head (HeyGen-avatar som säger manuset rakt in i kameran) + B-roll. Pauserna bortklippta (jump cuts), bild och ljud 10 % snabbare – läppsynken behålls.

## Mallen
- **Belöning:** en fakta att skryta med + lösningen på second hand-lukten.
- **Förväntan:** "Men varför?" (efter 2 s) → "en sak följer fortfarande med…" (efter ~15 s).
- **Hook:** loppan i förstoringsglaset + texten från första bildrutan.
- **Delbarhet:** "Skicka till någon som aldrig går förbi en loppis."
- **Förtroende:** historien sägs med "det sägs att" (lopp-förklaringen är den vanligaste men inte helt belagd), Reset-delen saklig.
- **CTA:** paket, spara upp till 45 %.

## Fakta (kontrollerat 2026-12-19)
- Loppmarknad = loppa + marknad, jfr franska *marché aux puces*. Saint-Ouen-marknaden växte ur lumpsamlarna (chiffonniers) utanför Paris stadsmur, officiellt 1885.
- Att namnet kommer av loppor i varorna är den vanligaste förklaringen, men inte bevisad → "det sägs att".

## Manus (avatarens röst)
Loppis kommer från ordet loppor. / Men varför? / Paris, 1800-talet. / Lumpsamlare sålde gamla kläder utanför stadsmuren. / Det sägs att de var så fulla av loppor… att folk kallade det loppornas marknad. / I dag är lopporna borta. / Men en sak följer fortfarande med dina Vinted-fynd… förra ägarens lukt. / Reset Wear tar bort dålig lukt… och fräschar upp. / Spraya. Häng över natten. Klart! / Skicka till någon som aldrig går förbi en loppis. / Beställ Reset Wear i paket idag, och spara upp till 45 procent.

## Versioner
- **v1** – 31,6 s, −14,9 LUFS. `python3 ads/030-loppis-loppor/v1/make.py && tools/hyperframes/render.sh ads/030-loppis-loppor/v1`, sedan `volume=-1.3dB` och omkodning (crf 21) under 50 MB.

## Att kolla
- `ref-loppor-forstoringsglas.png` är googlad – kontrollera rättigheterna eller byt mot en AI-bild innan annonsen körs betalt.
- Sprayklippet visar en annan kvinna än avataren.
- **v2** – 32,8 s, −14,9 LUFS. Texten flyttad ner (top 1150 px) så att den hamnar på bröstet i stället för över munnen. Reset-delen (Reset Wear … Klart!) och "Beställ … idag," använder nu avatarens eget AI-klipp (`ai-loppis-avatar-sprayar-kappa-gar-ut`): hon sprayar kappan, tar på den, ler, knäpper den och går ut genom dörren. Slutbilden kommer på "och spara upp till 45 procent".
- **v3** – 32,9 s, −15,0 LUFS. Pausen efter "loppor…" behålls (lät förut avhugget). Slutet kapades mitt i "procent" (röstfilen låg ~0,27 s efter och klipptes vid ljudspårets slut) – nu byggs ljudet i ett eget pass med 0,8 s tystnad efter. Klippen läggs på bildrutegränsen och hela spåret snabbas upp i ett steg, så läppsynken inte glider (v2 gled upp till ~0,2 s mot slutet).
