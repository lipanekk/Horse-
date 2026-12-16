---
typ: plan-mapy
hra: Horse
stav: navrh
upraveno: 2026-12-16
---

# Mapa – plán stavby v Roblox Studiu

![Plán mapy](../Assets/Reference/Mapa/mapa-plan.png)

- Skica od Filipa: `Assets/Reference/Mapa/mapa-skica.jpg`
- Plán s rozměry: `Assets/Reference/Mapa/mapa-plan.png`
- Koncept z Higgsfieldu: `Assets/Reference/Mapa/mapa-koncept-1.png` ⭐ a `mapa-koncept-2.png`
- Prompt pro Studio: `Mapa/PROMPT-ROBLOX-MODELY.md` ⭐ (s modely z Blenderu), záloha z Partů: `Mapa/PROMPT-ROBLOX-STUDIO.md`

## Co na mapě je
1. **Stáj**: 10 boxů (5 nahoře, 5 dole), uprostřed červený koberec.
2. **Šlechtírna**: na konci stáje, samostatná místnost za příčkou.
3. **Cesta**: hliněná, od dveří stáje se rozšiřuje k placu.
4. **Plac**: velká hliněná plocha s portály. Spawn hráče je tady.
5. **Plot**: obíhá plac a cestu až ke stáji (šedá čára ve skice).

## Souřadnice
- **Nula (0, 0, 0)** = střed vchodu do stáje, na úrovni podlahy.
- **+X** = do stáje (ke šlechtírně). **−X** = k placu.
- **+Z** = na obrázku dolů (k TRHU).
- 1 stud ≈ 28 cm. Kůň je ~5,5 studu vysoký, ~7 dlouhý.

## Rozměry (ve studech)
| Část | Velikost | Kde (X / Z) |
|---|---|---|
| Stáj celá | 82 × 42, výška stěn 14 | X 0 až 82 / Z −21 až 21 |
| Box pro koně | 12 široký × 14 hluboký | 5 v řadě, X 1 až 61 |
| Ulička | 12 široká | Z −6 až 6 |
| Červený koberec | 8 široký × 61 dlouhý | Z −4 až 4, končí u příčky |
| Šlechtírna | 20 × 40 | X 62 až 81 |
| Cesta | 8 u stáje → 24 u placu | X −75 až 0 |
| Plac | 40 × 137 | X −115 až −75 / Z −15 až 122 |
| Plot | výška 4, obíhá ~17 od placu | viz plán |

🤖 Čísla jsou návrh. Ve skice nejsou rozměry, tak jsem je odvodil od velikosti koně.

## Stáj
- **Box**: zídka vepředu (výška 5) s dvířky, uvnitř sláma. Nad boxem cedulka s číslem a jménem koně.
- **Koberec**: tenký Part (výška 0,2), Fabric, červená.
- **Vchod**: otvor 12 široký, bez dveří (ať hráč projde).
- **Příčka** u šlechtírny: dveře 8 široké, přesně na konci koberce.
- Vzhled podle `Assets/Reference/Budovy/staj.png` (červená střecha, dřevěné trámy).

## Šlechtírna
| Místo | Co tam je |
|---|---|
| **A** | podstavec pro 1. rodiče |
| **B** | podstavec pro 2. rodiče |
| **♥** | hnízdo/kolébka pro hříbě (uprostřed, u zadní stěny) |

Vzhled podle `Assets/Reference/Budovy/slechtirna.png`.

## Plac a portály
- **8 portálů na louky**: 4 vlevo, 4 vpravo, rozestup 23 studů.
- Portál 1 (Zelená louka) je nejblíž spawnu. Další se odemykají dál od něj.
- **Portál TRH** (žlutý) na konci placu: tam se prodávají koně.
- Portál: šířka 10, výška 14. Vzhled podle `Assets/Reference/Budovy/portal.png`.
- Zamčený portál: šedý vír + cedulka s cenou.

## Názvy v Exploreru
Pojmenuj přesně takhle. Skripty je pak najdou samy.

```
Workspace
└─ Mapa
   ├─ Zem              (tráva, Part 400 × 1 × 300)
   ├─ Plot
   ├─ Cesta
   ├─ Plac
   │  ├─ Spawn         (SpawnLocation)
   │  └─ Portaly
   │     ├─ Portal_1   … Portal_8
   │     └─ Portal_Trh
   │        (v každém Part "Dotyk", průhledný, CanCollide off)
   ├─ Staj
   │  ├─ Steny, Strecha, Podlaha, Koberec
   │  └─ Boxy
   │     └─ Box_01 … Box_10
   │        ├─ MistoKone   (neviditelný Part, kam se postaví kůň)
   │        ├─ Dvirka
   │        └─ Cedulka     (SurfaceGui)
   └─ Slechtirna
      ├─ Rodic_A, Rodic_B  (neviditelné Party)
      ├─ Hribe             (neviditelný Part)
      └─ Ovladani          (ProximityPrompt "Šlechtit")
```

## Pravidla stavby
1. Všechno **Anchored**.
2. Materiál **SmoothPlastic** (tráva Grass jde taky). Sedí k low-poly stylu.
3. Bloky zarovnávej po **1 studu** (Move snap = 1).
4. Každou část dej do své **složky/Modelu** podle stromu výš.
5. Budovy z Blenderu (stáj, šlechtírna, portál) vlož až jsou hotové. Do té doby **šedé kostky** stejné velikosti.

## Barvy (dočasné, než bude design.md)
| Co | Barva |
|---|---|
| Tráva | `#7CB342` |
| Hlína (plac, cesta) | `#A0682F` |
| Dřevo světlé (podlaha) | `#C8894A` |
| Dřevo tmavé (boxy) | `#8B5A2B` |
| Koberec | `#E53935` |
| Střecha | `#E04B3C` |
| Plot, kámen | `#6D6D6D` |
| Portál louka / TRH | `#3FE0D0` / `#FFCA28` |

## Pořadí stavby (odhad ~2 h)
1. Zem + plac + cesta (15 min)
2. Šedá krabice stáje + 10 boxů + koberec (30 min)
3. Šlechtírna: příčka, A, B, ♥ (15 min)
4. 9 portálů jako šedé rámy (20 min)
5. Plot (20 min)
6. Pojmenovat podle stromu a zkontrolovat Anchored (15 min)

## Otevřené otázky
1. **Jeden hráč, nebo víc?** Brief říká „každý hráč vlastní plochu“. Je tahle mapa jedna plocha (a vedle bude víc kopií), nebo jedna sdílená mapa pro všechny?
2. **TRH**: je to portál do jiného místa, nebo stánek přímo na placu?
3. Sedí 8 + 1 portálů, nebo chceš míň (MVP se 3 loukami)?
4. **Model stáje z Blenderu nesedí na skicu.** `Assets/3D modely/Budovy/staj.blend` má 4 boxy otevřené ven a žádnou uličku. Skica chce 10 boxů uvnitř, koberec a šlechtírnu na konci. Předělat model, nebo stáj postavit z Partů přímo ve Studiu?
