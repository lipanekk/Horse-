---
typ: prompt
hra: Horse
pro: Claude Code s Roblox Studio MCP
nahrazuje: PROMPT-ROBLOX-STUDIO.md (greybox z Partů)
upraveno: 2026-12-16
---

# Prompt: mapa s modely z Blenderu

Dva kroky: **A** uděláš ty ručně (import), **B** je prompt pro Clauda.

Reference:
- `Assets/Reference/Mapa/mapa-koncept-1.png` (jak to má vypadat) ⭐
- `Assets/Reference/Mapa/mapa-plan.png` (půdorys s rozměry)
- `Mapa/MAPA-PLAN.md` (podrobný plán)

---

## A) Import modelů do Studia (ty, ~15 min)

MCP neumí nahrát soubory z disku. Proto import uděláš ty.

1. V Exploreru vytvoř ve **ServerStorage** složku `Modely` a v ní složky `Budovy`, `Dekorace`, `Kone`.
2. **File → Import 3D** a vyber soubory ze složky `Assets/3D modely/export/`.
3. V okně importu nech **Anchored** zapnuté a dej **Import**.
4. Každý model přetáhni do správné složky. Jméno nech podle souboru (bez `.fbx`).

| Složka | Soubory | Nutné? |
|---|---|---|
| `Budovy` | `staj`, `portal` | ✅ ano |
| `Dekorace` | `1-zelena-louka-strom`, `-ker`, `-kamen`, `-kvetiny`, `-plot` | ✅ ano |
| `Kone` | `kun-01-bily` | ✅ ano (na test velikosti) |
| `Kone` | `kun-02` až `kun-25` | později, pro skripty |
| `Budovy` | `slechtirna` | ne, šlechtírna je už uvnitř stáje |

Louky 2–8 teď neimportuj. Přijdou na řadu, až se budou stavět louky.

---

## B) Prompt pro Clauda (vlož celý blok)

```text
Přestav mapu hry Horse v Roblox Studiu s hotovými modely z Blenderu.
Modely jsou importované v ServerStorage/Modely (Budovy, Dekorace, Kone).
NEVYMÝŠLEJ vlastní modely z Partů. Z Partů smí být jen: zem, plac, cesta, spawn
a neviditelné funkční Party (kolize, dotykové zóny, místa pro koně).

SOUŘADNICE (stejné jako v MAPA-PLAN.md)
- (0, 0, 0) = střed vchodu do stáje, úroveň podlahy. Horní plocha země je Y = 0.
- +X = do stáje ke šlechtírně. −X = k placu. +Z = k portálu TRH.

POMOCNÁ FUNKCE (napiš si ji jako první)
- place(model, cilovaVelikost, pozice, otoceniY):
  1. klon z ServerStorage, 2. Model:ScaleTo tak, aby měl cílovou velikost
  (podle GetExtentsSize), 3. otočit kolem Y, 4. posunout tak, aby SPODEK
  bounding boxu byl na Y = 0 a střed v (X, Z), 5. všechny BaseParty Anchored.
- Velikost FBX ber jako neznámou. Vždy změř GetExtentsSize a škáluj na cíl.

0) ÚKLID
- Když už existuje Workspace/Mapa z greyboxu: smaž jen viditelné stavby z Partů
  (stěny, střecha, rámy portálů, plot, dekorace). Zem, Plac, Cesta, Spawn a funkční
  Party (Dotyk, MistoKone, Rodic_A, Rodic_B, Hribe, Ovladani) nech.
- Když neexistuje: založ Workspace/Mapa a postav zem, plac, cestu a spawn takto:
  - Zem 400 × 1 × 300, střed (−20, −0.5, 50), Grass, #7CB342
  - Plac 40 × 0.2 × 137, střed (−95, 0.1, 53.5), #A0682F
  - Cesta: klín od (X −75, Z −10 až 14) k (X 0, Z −4 až 4), #A0682F
  - SpawnLocation "Spawn" 8 × 1 × 8 na (−95, 0.5, 0)

1) STÁJ (model "staj")
- Cíl: 82 dlouhá (X) × 42 široká (Z). Spodek na Y = 0.
- Bounding box: X 0 až 82, Z −21 až 21.
- Vchod (otvor 12 široký) musí koukat do −X, šlechtírna (srdce) je na +X konci.
  Boxy 01–05 jsou na straně Z−. Ověř screenshotem shora a případně otoč o 90/180°.
- Mesh "staj_Glow" (lucerny): Material Neon.
- Mesh "staj_Strecha": nech viditelný. Dej mu Attribute "Strecha" = true
  (skript ji později schová, když je hráč uvnitř).
- Kolize: meshe stáje CanCollide = false. Místo nich neviditelné Party
  (Transparency 1, Anchored) ve složce Staj/Kolize:
  podlaha 82 × 1 × 42 (Y −0.5 až 0.5), 4 obvodové stěny 1 silné a 14 vysoké,
  otvor ve vchodu Z −6 až 6, příčka na X 61–62 s dveřmi Z −4 až 4.
  Přepážky boxů NEdělej kolizní (koně stojí na místě, hráč jimi neprochází).
- Funkční Party (neviditelné, CanCollide false), když ještě nejsou:
  - Staj/Boxy/Box_01 až Box_10, v každém "MistoKone" 6 × 1 × 10 uprostřed boxu.
    Box_01–05: X střed 7, 19, 31, 43, 55, Z −13. Box_06–10: stejné X, Z +13.
  - Slechtirna/Rodic_A na (68, 0.5, −11), Rodic_B na (68, 0.5, 11),
    Hribe na (76, 0.5, 0). Pokud jsou podstavce a srdce v modelu jinde,
    posuň tyhle Party přesně na ně.
  - Slechtirna/Ovladani u srdce s ProximityPrompt, ActionText "Šlechtit".

2) PORTÁLY (model "portal")
- Cíl: šířka 12 (bez ohledu na původní velikost).
- Průchod portálu musí koukat do středu placu.
- Levá řada (průchod do +X): Portal_1 až Portal_4 na X = −112, Z = 25, 48, 71, 94.
- Pravá řada (průchod do −X): Portal_5 až Portal_8 na X = −78, Z = 25, 48, 71, 94.
- Portal_Trh: stejný model, šířka 16, na (−95, 0, 116), průchod do −Z.
  Jeho mesh "portal_Glow" přebarvi na #FFCA28. Pokud barvu přebijí vertex colors,
  nech původní a napiš to do reportu.
- U všech: "portal_Glow" = Material Neon.
- Do každého portálu přidej Part "Dotyk" do průchodu (Transparency 1,
  CanCollide false, CanTouch true) a Attribute "Louka" (string):
  1 ZelenaLouka, 2 Les, 3 Plaz, 4 Poust, 5 Bazina, 6 Hory, 7 Sopka, 8 DuhoveUdoli, Trh = "Trh".
- Meshe portálu: CollisionFidelity Hull.

3) PLOT (model "1-zelena-louka-plot")
- Výška dílu 4. Skládej díly za sebou podél lomené čáry (X, Z):
  (0,−8) (−40,−18) (−70,−32) (−120,−32) (−134,−18) (−134,128)
  (−120,140) (−70,140) (−56,128) (−56,26) (−40,16) (0,8).
- Každý díl natoč ve směru úseku. Poslední díl v úseku smí přečnívat max o půl dílu.
- Plot nesmí zasahovat do cesty ani do vchodu stáje.

4) DEKORACE (mimo plot a mimo stavby, Workspace/Mapa/Dekorace)
- strom: výška 14, 8 kusů. keř: výška 4, 8 kusů. kámen: výška 3, 8 kusů.
  květiny: výška 1.5, 12 kusů.
- Rozmísti náhodně, ale ne blíž než 6 studů ke stáji, plotu, placu nebo cestě.
  Náhodné otočení kolem Y, velikost ±15 %. Použij pevný seed (math.randomseed(7)).
- CollisionFidelity Box. Květiny CanCollide false.

5) TEST VELIKOSTI KONĚ
- Naklonuj "kun-01-bily", výška 6 studů, postav na MistoKone v Box_01,
  hlavou do uličky (k Z = 0).
- Nech ho tam jako ukázku. Ostatní koně zůstávají v ServerStorage pro skripty.

STROM V EXPLORERU (názvy dodrž, skripty je budou hledat)
Workspace/Mapa/{Zem, Cesta, Plot, Dekorace,
  Plac/{Plac, Spawn, Portaly/{Portal_1..Portal_8, Portal_Trh}},
  Staj/{staj (model), Kolize, Boxy/{Box_01..Box_10}},
  Slechtirna/{Rodic_A, Rodic_B, Hribe, Ovladani}}

NA KONCI
1. Zkontroluj: vše Anchored, nic nevisí ve vzduchu, nic nepropadá zemí,
   hráč projde vchodem stáje a dveřmi do šlechtírny.
2. Screenshoty: shora a izometrie zleva shora (jako mapa-koncept-1.png).
3. Report: jaký scale dostal každý model, co jsi musel otočit, co nevyšlo.
Neměň Lighting ani nic mimo Workspace/Mapa. ServerStorage/Modely jen čti.
```
