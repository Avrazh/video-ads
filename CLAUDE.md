# video-ads – instruktioner för Claude

Repot används för att ta fram videoannonser för RESET tillsammans med Avraz. Kommunicera på svenska.

## Målet och mallen (kortversion – allt finns i `brand/regler.md`)
**Skapa videor som kan gå viralt.** Varje beslut bedöms efter: *stannar folk, tittar de klart, delar de?*
Planera baklänges: **Belöning → Förväntan → Hook → Delbarhet → Förtroende → CTA.** Spela framlänges: hook → förväntan → belöning → förtroende → CTA.
Kontrollera alltid manus och klipp mot alla sex – och mot manusreglerna i `brand/regler.md` §3.
**Två typer av videor** (`brand/regler.md` §1b): *viral* (hela mallen, ca 70–80 %) och *varumärke/flöde* (ren och snygg för profilen, ca 20–30 %). Bestäm typ först.

**Aldrig (Avraz regler, detaljer i `brand/regler.md` §5 och `brand/claims.md`):**
- Effekten heter alltid **"Tar bort dålig lukt och fräschar upp."** (Move, Wear, Home) – aldrig "neutraliserar", "maskerar inte", "binder lukten". **Night har ingen luktborttagning** – där beskrivs lavendeldoften (se `brand/claims.md`).
- Inget pris i videon. Rösten läser aldrig webbadressen. Ingen "Just reset" i svenska annonser.
- Aldrig ljudeffekter. Inga riktiga produktfoton i packshots (bara AI-bilder). Inga generiska miljöord, inga hälsopåståenden.
- Texten i bild följer rösten ordagrant. Ändra aldrig en levererad version – nya versioner i ny mapp `vX`.

## Skills
- `/manus` – från idé till färdig idéplan och ElevenLabs-text, kontrollerad mot mallen och reglerna.
- `/analysera` – betygsätt en video enligt Avraz analysmall.
- `/bygg` – hämta material från Drive, klipp med `tools/build_ad.py`, granska, committa och leverera.

## Läs först
- `results/pagaende.md` – **pågående och öppna uppgifter** (läs i början av varje ny session)
- `brand/regler.md` – **regelboken**: mallen, manusregler, klippregler, Avraz regler, ElevenLabs, analysmallen
- `brand/claims.md` – tillåtna och förbjudna påståenden (följ alltid)
- `brand/brief.md` – produkter, priser, målgrupper, ton
- `brand/strategi.md` – kärninsikten och broderns virala strategi
- `brand/hooks.md` – hook-bank · `brand/ideer.md` – idébank · `brand/beskrivningar.md` – beskrivningar, hashtags, profiltext
- `brand/trybe/` – kreatörsbrief och vinkelbibliotek för Trybe (V01, V02 … – fasta id:n, uppdatera `logg.md` vid ändring)
- `results/log.md` – vad som fungerat · `assets/KATALOG.md` – allt importerat material

## Google Drive – Avraz material
- Mapp **branding**: https://drive.google.com/drive/folders/1BRJWZUcjb-Fqc3NvjX2t5-NYPbmcPNBI (delad med länk)
  - `video/` (1cfbd_VXVNYvcMVURBUzO0z65lXakc1Au) – nya klipp och annonser, med undermappar per tema (t.ex. `Reset move`, `Ull`)
  - `bilder/original` (1GGVuzi_lIo_5UCJqgmqQplBF3kZJzNJj), `bilder/generated` (14vnXuDU0CCBtTZr6wnwktAos3wY2WvOw)
- **Struktur (uppdaterad 2026-12-18):** `Annonser` (1xx1STqRtDNsNWIx0NFc8Hm7k_QJdHo0a) → `Video` (1oTg0H9sFLWFwf3GcYc-SNiFM9OWN10b3, färdiga videor; undermapp `PUBLICERADE` 16deDgYEbGpmNdxmlbE2ixRfYwGnXyaPg), `Bilder` (1rd933R8pLqHXGNLijUCP9_MgICW4MVFc, färdiga bildannonser), `Briefs` (16uGCAjeBrtQt_2SVVE5U1-bXfZvD_YRQ, briefer till kreatörer), `To-Do List` (Google Sheet 14O9sX-Ag3j-zzwBZGqggMuO3oJUYDKlXgeULkLDCkkk), `Annons material` (1ZoLzSDCwFU4SrEcT-YghGOB42Bp2Q2Qc) – råmaterial sorterat efter **ämne**:
  `00 Inkorg – allt nytt hamnar här` (1y_Gy42cC917-8figq2gbTJ0owS10NNZ7) · `02 Huskurer och myter` (1GO4_qMUyglz0zPElLKBKPZz0EJcxbGIs) · `03 Tvätt` (11jXlojaENK_NZMoEqI-kbBX-VhmctZpm) · `05 Kläder` (1tffAG702wZC7uMdDRL5vcivsoFAWOQIp) · `06 Träning och skor` (1J0R1NCzPuCYQHJ-nizLg_LJkuWXOXyl1) · `07 Sängen` (1_FCWkVmbBZSBJ7M02OWW--OmGrJ369Vr) · `08 Hemmet` (1Cld_Yx8n-jjXNbr9sxCCjM5O0QQBEB_Y) · `09 Grundaren och förtroende` (1-tWFSdUK_v5uoe5c-6zixRJzTSeyRJ1Y) · `10 Produkt – spray, flaskor, packshots` (1yeb8m0_HnA_B3N-Vd1nmXDUvUUfQvv5I) · `11 Folk och reaktioner – ansikten, skratt` (1f7ZhkfjO6njHqZhZsbgBVDQUTdhZkW8f) · `12 Röster – ElevenLabs` (1XHb_JTptR2HkEBM8J-VGga6A7LOxnVTd) · `13 Naturen` (1vMsSOTDxAN65x1-IQ5gXbAfBrtJSOul_) · `14 Resor och miljö` (1pZht0Fnyay-ukpU840WrEwlBl03Y3eme). (01 och 04 finns inte längre.)
  Nytt material: läs alltid `00 Inkorg` och de ämnesmappar Avraz nämner. Ett klipp i den mapp det passar bäst; allmänna klipp i 10/11. Filnamn: `källa-ämne-vad-som-händer.mp4` (avraz-/stock-/ai-/ref-).
- Lista filer: Drive-verktyget `search_files` med `parentId = '<mapp-id>'` (eller `modifiedTime > '…'`), alternativt
  `curl -sL "https://drive.google.com/embeddedfolderview?id=<mapp-id>"` och plocka `/file/d/<id>`.
- Ladda ner: `curl -sL -o fil "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"` (stora filer: hämta `uuid` ur HTML-svaret och lägg till `&uuid=`).
- **Ladda upp till Drive:** `python3 tools/drive_upload.py <mapp-id> fil.mp4=produkt_vinkel.mp4` (Apps Script-webbapp, se `tools/drive-upload/README.md`). Länken finns i Google-dokumentet **"RESET uppladdningslänk"** – läs det med Drive-verktyget och spara i `~/.reset_drive_upload_url` (aldrig i repot eller chatten). Färdiga videor → `Annonser/Video` (1oTg0H9sFLWFwf3GcYc-SNiFM9OWN10b3), namn `produkt_vinkel.mp4` (t.ex. `wear_rädda-kavajen.mp4`).
- Importera bara det som används; 1080×1920 H.264, bilder max 1920 px. Notera allt i `assets/KATALOG.md`.

## Pexels – sök och ladda ner själv (utan API-nyckel)
- **Sök:** pexels.com svarar 403 på direkta besök, så sök i stället med verktyget **WebSearch** (`allowed_domains: ["pexels.com"]`, engelska sökord, t.ex. "pexels video woman smelling sweater"). Video-ID:t är siffrorna sist i länken `pexels.com/video/<namn>-<ID>/`. Varje sökning ger bara några träffar – sök flera gånger med olika ord.
- **Ladda ner:** `curl -sL -o <ID>.mp4 "https://www.pexels.com/download/video/<ID>/"` (originalfilen). Lägg i en egen mapp i scratchpad.
- **Granska innan import:** `ffprobe` (format, längd) + kontaktark (`ffmpeg … fps=1/2,tile=…`) och titta på det. Välj stående klipp när det går; liggande beskärs till 9:16.
- **Importera:** som ovan, filnamn `stock-<ämne>-<vad-som-händer>.mp4` och "Pexels <ID>" i `assets/KATALOG.md`.
- **Nätverk:** nedladdningen kräver att miljön tillåter `www.pexels.com` och `videos.pexels.com`. Blockeras de (`Host not in allowlist`/403 från proxyn) i en molnsession: föreslå att lägga till dem i miljön (personen godkänner). På egen dator behövs inget.
- **HDR:** klipp i HLG/bt2020 (kolla `color_transfer` med ffprobe) tonmappas till SDR vid import – Hyperframes klarar inte HDR: `zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p`.
- Videoverktyg (ordtidsstämplar, ansiktsbeskärning, uppskalning m.fl.): se `tools/README.md` – installeras om i nya miljöer.

## Arbetsflöde
- Ny annons: `ads/NNN-kort-namn/` (nästa lediga nummer) med README.md (koncept, mallen ifylld) och `v1/ad.yaml`.
- Bygg: `python3 tools/build_ad.py ads/NNN-.../vX/ad.yaml` (se `tools/README.md`). Granska med kontaktark innan leverans.
- Stora filer: max ~50 MB per fil i git.
- Uppdatera hook-banken och `results/log.md` när något testas.

## Produktionsflöde
1. **Claude** skriver koncept, inspelningslista och ElevenLabs-manus (`/manus`).
2. **Avraz** filmar/hämtar klipp (egna, Pexels, AI i OpenArt) och genererar rösten i ElevenLabs, laddar upp i Drive.
3. **Claude** hämtar, klipper, lägger text, röst och slutbild (`/bygg`).

AI-klipp (ge till Avraz i promptlistor): 9:16, minst 720p, 5–10 s, en händelse per klipp, lugn kamera; flaskan med tydlig RESET-etikett i startbilden; ingen text i bilden; 2–3 varianter per scen.

## Teknik och begränsningar
- Format 9:16 1080×1920 standard; även 4:5, 1:1, 16:9. Text inom säkra ytor (ca 13–80 % av höjden).
- Ljud normaliseras till ca −14 till −16 LUFS.
- Claude kan inte höra ljud: använd manuset + silencedetect (och tal-till-text om det finns) för att dela rösten i fraser.
- Claude kan inte generera realistiska filmade scener eller musik – be om klipp. **Rösten genererar Claude själv via ElevenLabs-API:t** (se `results/pagaende.md` och `brand/regler.md` §6).
