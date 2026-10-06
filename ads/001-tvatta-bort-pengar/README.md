# 001 – Tvätta bort pengar

| | |
|---|---|
| **Status** | v7 klar (bara Elins röst, inga effekter) – redo att publicera |
| **Produkt/paket** | Hela serien (MOVE, WEAR, NIGHT, HOME) – inget pris i videon |
| **Målgrupp** | Bred – vuxna som tvättar ofta |
| **Plattform & format** | Meta Reels / TikTok, 9:16 |
| **Mål** | Köp |

## Koncept
Spargrisen i tvättmaskinen: varje onödig tvätt kostar el, vatten, tvättmedel och slitage. De flesta kläder är inte smutsiga – de luktar bara. Spraya i stället. "Don't wash. Just reset."

## Hook
"Du tvättar bort pengar." – spargris som snurrar i tvättmaskinen.

## Versioner
| Version | Datum | Ändring | Fil |
|---|---|---|---|
| v1 | 2026-10-06 | Original från InShot (21 s). Analys: `v1/analys.md` | `assets/video/ads/reset-001-v1-original.mp4` |
| v2 | 2026-10-06 | Omklippt, text i bild, logga, ny slutbild, utan ljud (17 s) | `v2/reset-001-v2-utan-ljud.mp4` |
| v2 | 2026-10-06 | Tajmad efter ElevenLabs-voiceover (24 s) | `v2/reset-001-v2.mp4` (bygg: `v2/ad.yaml`) |
| v7 | 2026-10-07 | Som v6 men utan ljudeffekter – bara rösten | `v7/reset-001-v7.mp4` |
| v6 | 2026-10-07 | Ny röst (ElevenLabs Elin – Neutral and Clear) i stället för Evelina. Pauser kortade, bildbyten på orden. "Så spraya istället." saknas i ljudfilen → kvinnan sprayar i en kort paus med texten + sprayljud (19,0 s) | `v6/reset-001-v6.mp4` |
| v5 | 2026-10-07 | Ny röst (ElevenLabs Evelina, naturligare), pauser kortade till ca 0,4 s, bildbyten på orden, "Reset tar bort dålig lukt – och fräschar upp." över slutbilden. "Ingen tvätt, ingen torkning." saknas i ljudfilen → visas som text på jeansscenen (18,4 s) | `v5/reset-001-v5.mp4` |
| v4 | 2026-10-07 | Utan engelska taglinen: rösten slutar efter "Ingen torkning.", sista scenen "Tvätta mindre. Spara pengarna.", slutbild "Tar bort dålig lukt." (21,9 s) | `v4/reset-001-v4.mp4` |
| v3 | 2026-10-06 | Inget pris; rösten slutar efter "Just reset."; genererad 4-pack-bild i slutbilden (22,9 s) | `v3/reset-001-v3.mp4` (bygg: `v3/ad.yaml`) |

## Kvar att göra
- [ ] Lägga på musik
- [ ] Nya sprayklipp (kavaj, säng, soffa) så alla varianter visas
- [x] Inget pris, ingen webbadress i rösten (v3)
- [ ] Ev. ny sista replik i ElevenLabs, t.ex. "Testa själv."

## Ny voiceover (v5) – mer naturlig
v3/v4-rösten (Sanna, hastighet 0,93) lät för robotisk. Nytt manus skrivet som talspråk – kommatecken i stället för punkt efter varje ord, inga långa pauser (Claude justerar pauserna i klippningen).

**Tagning:**
```
Du tvättar bort pengar.
El, vatten, tvättmedel… och kläderna slits ut.
Men de flesta kläder är inte ens smutsiga. De luktar bara.
Så spraya istället.
Ingen tvätt, ingen torkning.
Tvätta mindre – och spara pengarna.
Reset tar bort dålig lukt – och fräschar upp.
```
Om "Reset" får svenskt uttal: generera om sista raden som `Ri-sett tar bort dålig lukt – och fräschar upp.` Reserv: separat engelsk tagning `Reset.` som Claude klipper in.

Inställningar att prova: hastighet 1,0–1,05 · stabilitet 40–45 · likhet 75 · stil 0–15 · speaker boost på. Gör 3–4 tagningar och välj den bästa.

Bilder ↔ röst (Claude tajmar om): spargris → *Du tvättar bort pengar* · elmätare/vatten/tvättmedel → *El, vatten, tvättmedel…* · tröja/t-shirts → *…och kläderna slits ut* · skor/kavaj → *Men de flesta kläder… De luktar bara* · kvinnan sprayar → *Så spraya istället* · jeans → *Ingen tvätt, ingen torkning* · spargris → *Tvätta mindre – och spara pengarna* · slutbild → *Reset tar bort dålig lukt – och fräschar upp.* (slutbildstext: "Tar bort dålig lukt och fräschar upp.") Texterna i bild justeras så att de matchar rösten.

## Resultat
Se `results/log.md`.
