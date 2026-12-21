# 032 – Alla säger samma sak (alla produkter, viral/social proof)

**Koncept:** Supercut av Trybe-kreatörernas egna repliker. Molly börjar i helbild ("Här kommer ett lifehack…"). Hon krymper sedan till mitten av ett rutnät, och de andra poppar in medan de pratar. Tre personer kallar Reset ett *lifehack*, och tre säger att det *luktar gott*. Payoffen är "Du behöver inte tvätta lika ofta längre", och finalen 4×4 med alla: "Oavsett vad du behöver fräscha upp så finns det en Reset för det." Slutbilden ligger ovanpå det dämpade rutnätet. Avraz idé (2026-12-21).

## Mallen
- **Belöning:** igenkänningen när alla säger samma sak, och rutnätet som växer till 16 personer.
- **Förväntan:** fler och fler poppar in. Hur många blir de?
- **Hook:** Molly i helbild med "lifehack" i texten från första bildrutan.
- **Delbarhet:** "lifehack" (folk delar lifehacks) och 16 olika hem.
- **Förtroende:** riktiga kreatörer med egna röster, både män och kvinnor (Avraz i en ruta), olika användningar (kläder, skor, soffa, säng).
- **CTA:** slutbild med "Tar bort dålig lukt och fräschar upp.", paket och garanti.

## Repliker (ordagrant, kontrollerade mot kreatörernas egna undertexter)
1. Molly: "Här kommer ett lifehack till din Sunday reset."
2. Johanna: "Okej, det är definitivt årets lifehack."
3. Ebba: "Och det här är verkligen ett lifehack."
4. Molly: "Det luktar så gott."
5. Ebba: "Det luktar fräscht och nystädat."
6. Saw: "Luktar nytvättat och jättegott."
7. Johanna: "Du behöver inte tvätta lika ofta längre."
8. Carolina: "Oavsett vad du behöver fräscha upp så finns det en Reset för det."

Inga Night-repliker om lukt. Inga påståenden om att alla är kunder, eftersom AI-klipp finns med.

## Material
- **Trybe** (Drive `Annons material/Trybe Videos`): Molly, Johanna, Ebba, Saw (två videor), Carolina, Matilda, Sara, Layal och en okänd kreatör (svarta skor).
- **Avraz:** Wear-klippen med kavajerna.
- **AI** (`11 Folk och reaktioner` + Inkorgen): kvinna i soffan skrattar, sprayar svart kappa och går ut, luktar på tröja, luktar på handduk.

## Versioner
- **v1** – 20,7 s, −15,0 LUFS. Rutor förrenderade i `make.py` (inbrända undertexter bortzoomade där det går). Ljud: varje replik normaliserad till −16 LUFS och placerad på bildrutegränsen.
- **v2** – 31,8 s, −15,0 LUFS. Avraz önskemål: inte fokus på "lifehack" utan olika personer som säger olika saker, rösterna går ihop på slutet, "deodorant för kläderna" sist.
  - Ordning: Saw i helbild ("Jag tänkte att jag skulle lura min sambo.", egen rubrik "Prank på sambon!") → Carolina ("Har din sambo också illaluktande löpskor?") → Molly (jackorna) → Ebba (gästerna) → Sara (olycka i soffan) → Johanna (träningskläderna) → Saw ("Jag lovar, hen kommer tro att du har tvättat dom.").
  - Kör i 4×4: fem röster med 0,32 s mellanrum (−19,5 LUFS var), pratbubblor på rutorna. Sedan Carolina ensam: "Oavsett vad…". Slutbild "Deodorant för dina kläder." (ingen kreatör säger "deodorant", därför bara som text).
  - Sara och Layal var HLG-HDR och är omkodade till SDR (Hyperframes klarar inte HDR).
