# 034 – Julbordet sitter kvar i kavajen (WEAR, viral)

**Koncept:** Frågehook i julbordstider: "Varför luktar kavajen julbord dagen efter?" Svaret (maten, ljusen, en hel kväll vid samma bord → osen sätter sig i tyget) leder till Reset Wear. Belöningen är att julbordet blir ett minne, inte en lukt. Vinkel som inte finns i tidigare Wear-annonser eller i `brand/dagliga-wear-logg.md`: **middags-/julbordslukt i kavajen** (nära Trybe V16, men för kavajen och i julbordstider). Typ: viral, ca 25 s. Utkast – Avraz godkänner före publicering.

## Mallen (planerad baklänges)
- **Belöning:** "Så blir julbordet ett minne, inte en lukt." – man i kavaj som ler vid festbordet.
- **Förväntan:** frågan i hooken öppnar varför. Svaret kommer i tre steg (maten, ljusen, kvällen) och sedan "Osen sätter sig i tyget".
- **Hook:** igenkänning – tanken man har dagen efter julbordet, med text från första bildrutan. Skapar ingen skam ("luktar du") utan handlar om kavajen.
- **Delbarhet:** "tagga den som alltid luktar julbord i kavajen" – säsongsigenkänning.
- **Förtroende:** Avraz egna klipp (sprayar kavaj, luktar på rock), riktig flaska med etikett.
- **CTA:** slutbild WEAR, "För kavajer, kappor och stickat.", spara upp till 45 % med paket, resetlabs.se, 60 dagars garanti.

## Rösttext (ElevenLabs, Peter, eleven_v4, speed 1,2, stability 0,4, similarity 0,75, style 0,1)
> Varför luktar kavajen julbord dagen efter? Maten, ljusen, en hel kväll vid samma bord. Osen sätter sig i tyget. Reset Wear. Spraya, låt torka, klart. Tar bort dålig lukt, och fräschar upp. Så blir julbordet ett minne, inte en lukt. Reset Wear, för kavajer, kappor och stickat. Spara upp till fyrtiofem procent med paket.

Tagning 2 av 2 vald (något tätare tempo). **OBS:** tal-till-text-kontrollen gick inte att köra (stable-ts gick inte att installera och Whisper-modellen blockerades av nätverket) – rösten är därför bara kontrollerad med ElevenLabs tidsstämplar och silencedetect. Lyssna på uttalet av "julbord" och "Reset Wear" innan godkännande.

## Ordlista (varje sak rösten nämner syns i bild)
| Rösten | Bild |
|---|---|
| Varför luktar kavajen | man i kavaj |
| julbord | julbordet uppifrån |
| Maten | någon serverar ett fat |
| ljusen | tända ljus på bordet |
| en hel kväll vid samma bord | festbord med gran och sällskap |
| tyget | kavajer på galge |
| Reset Wear | Wear-flaskan med etikett (AI-klipp) |
| Spraya / låt torka / klart | Avraz sprayar kavaj / fuktfläck som torkar / luktar på kavajen |
| Tar bort dålig lukt | Avraz luktar på rocken |
| julbordet ett minne | ljus och gran, sedan glad man i kavaj |

## Pexels-källor (gratis licens)
5740029 (julbord uppifrån) · 5740030 (serverar fat) · 6139586 (ljus på bordet) · 6289653 (vänner vid bordet) · 5722538 (ljus och gran)
Importerade utdrag: `stock-wear-julbord-*.mp4`.

## Versioner
- **v1** (2026-12-21): första utkastet. Byggt med `v1/make.py`, −15 LUFS.
