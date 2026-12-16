---
typ: herni-brief
nazev: Horse
zanr: simulator
stav: brief
verze: 1
vytvoreno: 2026-12-16
pitch: Chytej divoké koně na loukách, šlechti z nich nové druhy a posbírej všechny do své stáje!
core_loop: chytit koně na louce → šlechtit 2 koně → hříbě (nový druh) → splnit návštěvu / vydělat mince → upgrade stáje a nová louka
hacek: Sběratel – každá louka má jinou minihru chytání, hříbě může zmutovat (zlaté/duhové/svítící) a recepty šlechtění jsou tajné.
styl: hranatý low-poly, trochu meme, veselá nálada, Roblox avatar
mapa: vlastní plocha se stájí + portál na louky, příroda, velká (8 luk)
hraci: vedle sebe
mena: 1 + vzácná (mince + zlaté podkovy)
progrese: sbírání (Kniha koní) + nové louky + rebirth
rozsah_mvp: velká
dalsi_krok: A2 Fázování
plan: "[[Horse - plan]]"
tags:
  - roblox
  - hra/brief
  - zanr/simulator
aliases:
  - Horse
  - Koňská stáj
---

# Horse

## Pitch
Chytej divoké koně na loukách, šlechti z nich nové druhy a posbírej všechny do své stáje!

## Core loop
- **Každých 10 s:** chytáš koně na louce (minihra), stáj mezitím sama vydělává mince.
- **Každých 5 min:** přijde **návštěva s přáním** (král chce nejrychlejšího koně, princezna nejhezčího). Vyšlechtíš nebo zkrášlíš koně a dostaneš odměnu. Vyzvedneš hříbě ze šlechtírny.
- **Dlouhý cíl:** mít všechny druhy v **Knize koní**, odemknout všech 8 luk, udělat rebirth.

## Háček
**Sběratel:**
- Každá louka má **jinou minihru** chytání (mrkev, plížení, laso…).
- Hříbě má malou šanci na **mutaci**: zlatá, duhová, svítící barva.
- Recepty šlechtění jsou **tajné**. V Knize koní jsou neobjevení koně jen jako stín.

## Styl
- **Art styl:** hranatý low-poly (ploché plochy, ostré hrany, málo polygonů) + trochu meme (drzý úsměv, výrazné oči). ✔ Filip
- **Nálada:** veselá – slunce, barevné louky, vtipní koně.
- **Postava:** vlastní Roblox avatar.
- **Reference:**
  - `Assets/Reference/Kone/bily-kun-hranaty.png` ⭐ schválený styl
  - `Assets/Reference/Kone/cerny-kun-hranaty.png` ⭐ schválený styl
  - `Assets/Reference/Kone/*-6-stran.png` (kulatá verze, zamítnutá)
  - `Assets/Reference/Styl/` (4 první styly světa)

## Mapa
- **Typ:** každý hráč má vlastní plochu (ne ostrov) se **stájí**, kterou vylepšuje. Na ploše je **portál** na louky.
- **Prostředí:** příroda – 8 luk (viz tabulka níže).
- **Velikost MVP:** velká (8 luk).

## Hráči, měna, progrese
- **Hráči:** vedle sebe. Každý má svou stáj, na loukách se potkávají a vidí koně ostatních.
- **Měna:** mince (na všechno) + **zlaté podkovy** (vzácné, hlavně od návštěv). 🤖 název podkov
- **Progrese:** Kniha koní + odemykání luk za mince + rebirth.
  - 🤖 Návrh: při rebirthu zůstane Kniha koní (objevené druhy), stáj a mince se vynulují, dostaneš multiplikátor mincí. Doladit ve Fázování.

## MVP rozsah
- 8 luk, ~25 druhů koní, 3 typy návštěv, 1 rebirth.
- Stáj: boxy pro koně, šlechtírna, upgrady (víc boxů, rychlejší šlechtění, víc mincí).
- Koně mají vlastnosti **rychlost** a **krása** (potřeba pro návštěvy).
- Zkrášlování koní (učesat, ozdobit) pro návštěvy typu „nejhezčí kůň“.

## Louky a koně (návrh 🤖, ke schválení)

### Louky
| # | Louka | Minihra chytání |
|---|---|---|
| 1 | Zelená louka | Nabídni mrkev (klidně se přiblížit) |
| 2 | Les | Plížení (nesmíš šlápnout na větvičku) |
| 3 | Pláž | Laso ve správnou chvíli (vlny) |
| 4 | Poušť | Honička (dohnat koně) |
| 5 | Bažina | Skákání po kamenech |
| 6 | Zasněžené hory | Stopování v sněhu |
| 7 | Sopka | Uhýbání lávě + laso |
| 8 | Duhové údolí | Rytmus (klikat do rytmu) |

🤖 Minihra je **na louku**, ne na každého koně zvlášť. 25 různých miniher by bylo moc práce. Vzácní koně můžou mít těžší verzi.

### Koně (~25)
| # | Kůň | Jak získat | Louka / recept |
|---|---|---|---|
| 1 | Bílý | chytit | Zelená louka |
| 2 | Černý | chytit | Zelená louka |
| 3 | Hnědý | obojí | Zelená louka / Černý + Rezavý |
| 4 | Šedý | jen šlechtit | Bílý + Černý |
| 5 | Rezavý | chytit | Les |
| 6 | Strakatý | obojí | Les / Bílý + Hnědý |
| 7 | Mechový | chytit (vzácný) | Les |
| 8 | Plavý | chytit | Pláž |
| 9 | Mořský (modrý) | chytit | Pláž |
| 10 | Perleťový | jen šlechtit | Bílý + Mořský |
| 11 | Pískový (žlutý) | chytit | Poušť |
| 12 | Kaktusový (meme) | chytit | Poušť |
| 13 | Velbloudí (s hrbem, meme) | jen šlechtit | Plavý + Pískový |
| 14 | Bahenní | chytit | Bažina |
| 15 | Žabí (meme) | jen šlechtit | Bahenní + Mechový |
| 16 | Sněhový | chytit | Zasněžené hory |
| 17 | Ledový | obojí | Hory / Sněhový + Mořský |
| 18 | Chlupatý jak | jen šlechtit | Sněhový + Hnědý |
| 19 | Lávový | chytit | Sopka |
| 20 | Popelavý | obojí | Sopka / Šedý + Lávový |
| 21 | Parní | jen šlechtit | Lávový + Ledový |
| 22 | Ohnivý | jen šlechtit | Lávový + Pískový |
| 23 | Mrakový (s křidélky) | chytit | Duhové údolí |
| 24 | Hvězdný | chytit (jen v noci) | Duhové údolí |
| 25 | **Duhový** (legendární) | jen šlechtit | Mrakový + Hvězdný |

**Mutace (na každém hříběti):** zlatá / duhová / svítící. Šance ukázat v %.

### Návštěvy
| Návštěva | Chce | Odměna |
|---|---|---|
| Král | nejrychlejšího koně (rychlost) | hodně podkov |
| Princezna | nejhezčího koně (krása, ozdoby) | podkovy + ozdoby |
| Farmář | konkrétní druh koně | mince |

## Mimo Bránu 🤖
- **Monetizace:** gamepassy 2× mince, druhá šlechtírna, rychlejší šlechtění. Balíčky podkov za Robux. Lektvar štěstí na mutaci (se šancemi v %).
- **Eventy:** počasí na loukách (bouřka, duha = vzácní koně), noc (svítící koně), sezónní koně (Vánoce: sobí kůň). Týdenní event louka.
- **Zvuky:** řehtání, klapot kopyt, cinknutí mincí, fanfára při novém druhu v Knize koní.
- **Co NEdělat:**
  1. Placené náhodné věci bez ukázaných šancí v %.
  2. 25 unikátních miniher (jedna na louku stačí).
  3. Monetizovat dřív, než je chytání a šlechtění zábavné.

## Poznámky k žánru
- Logika peněz a šlechtění na **serveru**, ne na klientu.
- Ukládání (**DataStore**) od začátku: koně, Kniha koní, mince, podkovy, upgrady.
- Hraje se hlavně na **mobilu** → velká tlačítka, jednoduché UI.
- Placené šance (mutace, lektvary): povinně šance v % (součet 100 %) a PolicyService. Pro první verzi jen za herní měnu.
- **Častá chyba simulátoru:** málo obsahu. Tady opačné riziko: 8 luk je hodně. Když to bude trvat dlouho, vydat s 3 loukami a zbytek v updatech.

## Rozhodnutí
| Otázka | Odpověď | Kdo |
|---|---|---|
| Hlavní pocit | Radost ze sbírání | ✔ Filip |
| Příběh | Žádný, cíl = všechny druhy | ✔ Filip |
| Háček | Sběratel (minihry, mutace, tajné recepty) | ✔ Filip |
| Pitch | Chyť, vyšlechti, posbírej | ✔ Filip |
| Žánr | Simulátor | 🤖 skill |
| Core loop | Mix (sám chytá + stáj vydělává) | ✔ Filip |
| Každých 5 min | Návštěvy s přáním (král, princezna…) | ✔ Filip |
| Art styl | Hranatý low-poly, trochu meme | ✔ Filip |
| Nálada | Veselá | ✔ Filip |
| Postava | Roblox avatar | ✔ Filip |
| Typ mapy | Vlastní plocha + portál na louky | ✔ Filip |
| Prostředí | Příroda | ✔ Filip |
| Počet luk | 8+ | ✔ Filip |
| Hráči | Vedle sebe | ✔ Filip |
| Měna | Mince + vzácná | ✔ Filip |
| Název vzácné měny | Zlaté podkovy | 🤖 skill |
| Progrese | Sbírání + louky + rebirth | ✔ Filip |
| MVP | Velká | ✔ Filip |
| Seznam luk a koní | Návrh v tabulce | 🤖 skill |

## Brána do další fáze
| # | Bod | Stav |
|---|---|---|
| 1 | Pitch | ✅ |
| 2 | Žánr | ✅ |
| 3 | Core loop | ✅ |
| 4 | Háček | ✅ |
| 5 | Vizuální styl | ✅ |
| 6 | Mapa | ✅ |
| 7 | Hráči | ✅ |
| 8 | Měna | ✅ |
| 9 | Progrese | ✅ |
| 10 | MVP rozsah | ✅ |

**Do Fázování (A2) jen když je všech 10 ✅.**
