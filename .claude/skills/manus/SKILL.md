---
name: manus
description: Skriv en ny RESET-videoidé och ElevenLabs-manus enligt vår mall (belöning → förväntan → hook → delbarhet → förtroende → CTA) och manusreglerna. Använd när Avraz vill ha en idé, ett koncept, ett manus eller en röst-text. Kollar inte vilket material som finns – det gör materialsteget.
---

# /manus – från idé till ElevenLabs-text

Läs `brand/regler.md` (hela). Förbuden står i `CLAUDE.md`. Välj ingredienser i `brand/bank.md` (problem, vinkel, idé eller format; hooks och avslut som förslag) och kolla annonsregistret i `results/logg.md` så att kombinationen inte redan är gjord. Svara på svenska, kort.

Du skriver bara manuset. Kolla inte vilket material som finns (`assets/KATALOG.md`, Drive, Pexels) – det gör materialsteget (`CLAUDE.md`, produktionsflödet steg 2). Skriv det som berättar historien bäst, inte det som är lättast att hitta klipp till.

## Steg
0. **Bestäm typ** (`regler.md` §1b): *viral* (hela mallen) eller *varumärke/flöde* (ren och snygg – hoppa över krav på hook/belöning/delning, men följ förbuden). Fråga Avraz om det är oklart.
1. **Förstå uppdraget:** produkt (Move/Wear/Night/Home) och vad Avraz vill få fram.
   **Osäker eller ingen färdig idé** (bara en produkt, ett problem eller ett tema)? Ge först **2–3 korta idéförslag** – för varje: belöning (vilka sorter), hook, delningsutlösare och uppskattad viralitetspotential x/10, plus din rekommendation. Låt Avraz välja, och gå sedan vidare till steg 2 med den valda idén.
2. **Planera baklänges** – fyll i tabellen:

   | Steg | Innehåll |
   |---|---|
   | 1. Belöning | Vilka minst två sorter (igenkänning, kunskap, nytta, underhållning)? Levererar *Reset* belöningen? |
   | 2. Förväntan | Den öppna frågan i början – var besvaras den? |
   | 3. Hook (0–3 s) | Bild med rörelse + text från första bildrutan |
   | 4. Delbarhet | Utlösaren i bild ("Skicka till…", "Tagga…", "Visste du…?") |
   | 5. Förtroende | Reaktion, blindtest, grundaren, fakta, garanti |
   | 6. CTA | Röst: "Beställ … idag." Text: resetlabs.se |

3. **Skriv manuset** rad för rad med bild och röst (tabell: tid · bild · röst · text i bild). Beskriv bilden så tydligt att materialsteget kan hitta eller beställa den. Sikta på 20–30 s.
4. **Kontrollera mot manusreglerna** (`regler.md` §3): fråga först, det tittaren försökt, löfte inom 5 s, myt som vänds, konkret tal, numrerade steg, levande verb, "spara/skicka + skäl", ny anledning att stanna var 5–10 s, fråga 2 direkt efter svaret på fråga 1 (regel 12). Vilket "efteråt" säljer videon, och syns det i bild (regel 13)? Vilken inre mening säger hooken, och vem vill tittaren vara? Vad säger det om tittaren att hen delar videon (regel 14)? Säg vilka som används och vilka som saknas.
5. **Kontrollera förbuden** (`CLAUDE.md`): "Tar bort dålig lukt och fräschar upp" (inte Night), inga hälso- eller bakteriepåståenden, Reset syns inte före sin tur.
6. **Röstmanus** enligt `regler.md` §6 i ett kodblock + fonetisk reservrad. Räkna orden och uppskatta längden (`regler.md` §6). Rösten genereras först när Avraz godkänt manuset (i `/bygg` eller när han ber om rösten).
7. **Uppskattat betyg** (belöning, förväntan, hook, delbarhet → viralitetspotential x/10) och vad som kan höja det.
8. **Vänta på godkännande** innan något redigeras (Avraz svarar i chatten, eller flyttar PDF:en till `Manus/Godkända för produktion`). Erbjud att spara idén i `brand/bank.md` (avsnitt 4).
9. **Sparas manuset som annons** (`ads/NNN-…/README.md`): gör manus-PDF:en till Drive `Annonser/Manus` med `python3 tools/manus_pdf.py ads/NNN-… --ladda-upp`.
