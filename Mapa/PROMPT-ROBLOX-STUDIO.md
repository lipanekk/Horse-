---
typ: prompt
hra: Horse
pro: Claude Code s Roblox Studio MCP (jde i do Studio Assistanta)
upraveno: 2026-12-16
---

> ⚠️ Nahrazeno: použij `Mapa/PROMPT-ROBLOX-MODELY.md` (s modely z Blenderu). Tenhle greybox je jen záloha.

# Prompt: postav greybox mapy v Roblox Studiu

**Jak použít:** otevři prázdné místo (Baseplate) v Roblox Studiu, připoj MCP a vlož celý blok níž.

Reference, které má vedle sebe:
- `Assets/Reference/Mapa/mapa-koncept-1.png` (jak to má vypadat) ⭐
- `Assets/Reference/Mapa/mapa-plan.png` (půdorys s rozměry)
- `Mapa/MAPA-PLAN.md` (podrobný plán)

---

```text
Postav v Roblox Studiu greybox mapy pro hru Horse (chytání a šlechtění koní).
Jen z Partů, žádné meshe. Hotové 3D modely se vloží později.

STYL
- Low-poly, veselé barvy, materiál SmoothPlastic (tráva Grass).
- Všechno Anchored. Zarovnání na 1 stud.

SOUŘADNICE
- (0, 0, 0) = střed vchodu do stáje, úroveň podlahy (horní plocha země je Y = 0).
- +X = do stáje směrem ke šlechtírně. −X = k placu. +Z = k portálu TRH.

1) ZEM
- Part "Zem": 400 × 1 × 300, střed (−20, −0.5, 50), Grass, #7CB342.

2) PLAC (hlína, #A0682F)
- Part "Plac": 40 × 0.2 × 137, střed (−95, 0.1, 53.5). Rohy můžeš zaoblit válci.
- SpawnLocation "Spawn": 8 × 1 × 8 na (−95, 0.5, 0), bílý.

3) CESTA (hlína, #A0682F)
- Klínová cesta od placu (X = −75, šířka 24, Z −10 až 14) k vchodu stáje (X = 0, šířka 8, Z −4 až 4).
- Postav ji z 3–4 navazujících Partů nebo WedgeParty.

4) PORTÁLY (Model "Portaly" ve složce Plac)
- 8 portálů: rám 10 široký, 14 vysoký, 4 hluboký. Šedý kámen #6D6D6D + dřevěné sloupy #8B5A2B.
- Uvnitř rámu plochý Part "Vir" (Neon, #3FE0D0).
- Uvnitř každého portálu Part "Dotyk": průhledný (Transparency 1), CanCollide false, CanTouch true.
- Levá řada (čelem k +X): Portal_1 až Portal_4 na X = −113, Z = 25, 48, 71, 94.
- Pravá řada (čelem k −X): Portal_5 až Portal_8 na X = −77, Z = 25, 48, 71, 94.
- Do každého portálu přidej Attribute "Louka" (string): 1 ZelenaLouka, 2 Les, 3 Plaz, 4 Poust,
  5 Bazina, 6 Hory, 7 Sopka, 8 DuhoveUdoli.
- Portal_Trh: větší (14 široký, 16 vysoký), vír Neon #FFCA28, na (−95, 0, 118), čelem k −Z.

5) PLOT (Model "Plot", dřevo #8B5A2B, výška 4)
- Plot obíhá plac s odstupem ~17 studů a podél cesty vede až ke stáji.
- Body lomené čáry (X, Z): (0,−8) (−40,−18) (−70,−32) (−120,−32) (−134,−18) (−134,128)
  (−120,140) (−70,140) (−56,128) (−56,26) (−40,16) (0,8).
- Mezi body sloupky po 8 studech a 2 vodorovná prkna.

6) STÁJ (Model "Staj")
- Půdorys X 0 až 82, Z −21 až 21. Podlaha #C8894A. Stěny 1 silné, 14 vysoké, #C8894A s trámy #8B5A2B.
- Vchod: otvor 12 široký ve stěně X = 0 (Z −6 až 6).
- Střecha: červená sedlová #E04B3C. Dej ji do vlastního Modelu "Strecha", ať jde schovat.
- "Koberec": 61 × 0.2 × 8, střed (30.5, 0.1, 0), Fabric, #E53935.
- Složka "Boxy": Box_01 až Box_10. Každý box 12 široký × 14 hluboký.
  - Box_01–05: severní řada, Z −20 až −6, X začíná na 1, 13, 25, 37, 49.
  - Box_06–10: jižní řada, Z 6 až 20, stejné X.
  - Mezi boxy přepážky (výška 7). Vepředu zídka výška 5 s Partem "Dvirka" 6 široký.
  - Uvnitř Part "MistoKone": 6 × 1 × 10, neviditelný, CanCollide false, uprostřed boxu.
  - Nad zídkou Part "Cedulka" se SurfaceGui a TextLabel s číslem boxu.
  - Podlaha boxu sláma #E8C35A.

7) ŠLECHTÍRNA (Model "Slechtirna", uvnitř stáje)
- Příčka na X = 61–62 se dveřmi 8 širokými (Z −4 až 4).
- Místnost X 62 až 81, Z −20 až 20.
- "Rodic_A": podstavec 6 × 1 × 6 na (68, 0.5, −11). "Rodic_B": stejný na (68, 0.5, 11). Barva #F4E1C1.
- "Hribe": hnízdo (Cylinder 8 průměr, 1 vysoký, #FFD54F) na (76, 0.5, 0).
- "Ovladani": Part u hnízda s ProximityPrompt, ActionText "Šlechtit".

8) DEKORACE
- Pár low-poly stromů (kmen + 2–3 zelené kostky) a šedých kamenů na trávě mimo plot.

STROM V EXPLORERU (dodrž názvy, skripty je budou hledat)
Workspace/Mapa/{Zem, Plot, Cesta, Plac/{Plac, Spawn, Portaly/{Portal_1..Portal_8, Portal_Trh}},
Staj/{Podlaha, Steny, Strecha, Koberec, Boxy/{Box_01..Box_10}}, Slechtirna/{Rodic_A, Rodic_B, Hribe, Ovladani}, Dekorace}

NA KONCI
1. Zkontroluj, že je všechno Anchored a že nic nevisí ve vzduchu ani nepropadá zemí.
2. Udělej screenshot shora a z úhlu jako koncept (izometrie zleva shora).
3. Vypiš počet Partů a cokoliv, co se nepovedlo.
Neměň Lighting ani nic mimo Workspace/Mapa.
```
