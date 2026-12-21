# 033 – Lukta aldrig på dina löparskor (MOVE, viral, utan röst)

**Koncept:** Tyst annons för träningsfolk med snabba klipp på ca 0,8 s, mest Pexels. Hooken är en man som luktar på sin löparsko och grimaserar, med texten "Lukta aldrig på dina löparskor." Därefter kommer problemmontaget (svett, omklädningsrummet, gymväskan, samma skor igen, Carolina luktar och grimaserar). Sedan visas RESET MOVE och sprayas på flera skor ("Spraya. Låt torka. Klart."). Belöningen är att man knyter skorna och springer ut, med "Tar bort dålig lukt och fräschar upp." Slutbilden ligger över löparen i skogen. Avraz beställning (2026-12-21): "bra hook, Move, utan röst, sport och skor, snabba klipp, Pexels".

## Mallen
- **Belöning:** fräscha skor och ut och springa – rörelse och frihet efter "äcklet".
- **Förväntan:** varför ska man aldrig lukta? Grimasen svarar direkt, och montaget bygger upp problemet fram till lösningen.
- **Hook:** ansiktet som grimaserar mot skon, med text från första bildrutan.
- **Delbarhet:** igenkänning ("tagga den som har löparskorna i hallen") och en vardagsgrimas alla känner igen.
- **Förtroende:** riktiga flaskor med etiketten (Matilda, Avraz hall), många olika skor, riktig kreatör (Carolina).
- **CTA:** slutbild RESET MOVE, "För skor, gymväskor och träningskläder.", spara upp till 45 % med paket, resetlabs.se, 60 dagars garanti.

## Regler
Ingen röst, inga ljudeffekter, ingen musik (tyst fil – lägg plattformens musik vid publicering om ni vill). Inget pris. Effektmeningen är "Tar bort dålig lukt och fräschar upp."

## Versioner
- **v1** (2026-12-21): 18,6 s, 1080×1920, utan ljud. 16 klipp, slutbild från 14,6 s.
  - Hookbilden är AI-klippet (360×640) uppskalat med lanczos + skärpa. Real-ESRGAN var för långsam på CPU.
  - Drive: `move_lukta-aldrig-pa-loparskorna.mp4`.
- **v2** (2026-12-21): samma bilder, nu med röst av **Peter** (ElevenLabs), genererad direkt via API:t. Tagning 1 av 2, kontrollerad med tal-till-text.
  - Rösten är 10 % snabbare. Klippen följer fraserna, och texten i bild är ordagrant rösten. 22,6 s, −15 LUFS.
  - Inställningar: eleven_multilingual_v2, stability 0,4, similarity 0,75, style 0,1, speed 1,05.
  - Drive: `move_lukta-aldrig-pa-loparskorna-v2.mp4`.
- **v3** (2026-12-21): Peter med den nyare modellen **eleven_v4** (speed 1,2) – Avraz tyckte att v2-modellen lät sämre. Rösten snabbas inte upp i efterhand; bara pauserna mellan fraserna kortas. "…" är ersatt med kommatecken (gav långa pauser). Tagning c av 4, kontrollerad med tal-till-text. 23,2 s, −15 LUFS. Drive: `move_lukta-aldrig-pa-loparskorna-v3.mp4`.

### Rösttext (ElevenLabs)
> v3: Lukta aldrig på dina löparskor. Svett, omklädningsrummet, gymväskan, och samma skor igen. Lukten sitter kvar. Reset Move. Spraya, låt torka, klart. Tar bort dålig lukt, och fräschar upp. Reset Move, för skor, gymväskor och träningskläder. Spara upp till fyrtiofem procent med paket.
>
> v2: Lukta aldrig på dina löparskor… Svett, omklädningsrummet, gymväskan… och samma skor igen. Lukten sitter kvar. Reset Move. Spraya, låt torka… klart. Tar bort dålig lukt, och fräschar upp. Reset Move, för skor, gymväskor och träningskläder. Spara upp till fyrtiofem procent med paket.

## Pexels-källor (gratis licens)
5712806 (svett) · 6388879 (omklädningsrum) · 8053942 (gymskåp) · 7644257 (fötter i sneakers) · 8995265 (knyter vita sneakers) · 8533112 (knyter löparsko på banan) · 2910036 (löparskor på gatan) · 19771786 (löpare på skogsväg)
