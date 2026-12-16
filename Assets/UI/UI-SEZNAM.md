---
typ: ui-seznam
hra: Horse
stav: navrh
upraveno: 2026-12-16
---

# Horse – seznam všech UI

⭐ = MVP (bez toho hra nejde) · 🔹 = později

## 1. Vždy na obrazovce
| # | Obrazovka | Co tam je | |
|---|---|---|---|
| 1 | **HUD** | mince, zlaté podkovy, tlačítka: Kniha, Moje koně, Obchod, Upgrady; malý tracker návštěvy | ⭐ |
| 2 | **Toasty** | „+50 mincí“, „Kůň chycen!“, „Hříbě je hotové“ | ⭐ |

## 2. Chytání
| # | Obrazovka | Co tam je | |
|---|---|---|---|
| 3 | **Portál – výběr louky** | 8 karet luk, zamčené s cenou, koně, které tam žijí | ⭐ |
| 4 | **Minihra (overlay)** | 1 šablona: ukazatel, časomíra, velké akční tlačítko, nápověda louky | ⭐ |
| 5 | **Chycen!** | kůň, rychlost, krása, „NOVÝ DRUH“ štítek, tlačítko Do stáje | ⭐ |
| 6 | **Utekl!** | kůň utekl, zkusit znovu | ⭐ |

## 3. Stáj
| # | Obrazovka | Co tam je | |
|---|---|---|---|
| 7 | **Moje koně** | mřížka koní, filtr (louka, mutace), řazení podle rychlosti/krásy, x/10 boxů | ⭐ |
| 8 | **Detail koně** | velký obrázek, rychlost, krása, mutace, tlačítka: Do boxu, Šlechtit, Zkrášlit, Prodat | ⭐ |
| 9 | **Šlechtírna** | slot A + slot B, recept (nebo ???), čas, tlačítko Šlechtit, odpočet | ⭐ |
| 10 | **Hříbě – odhalení** | vajíčko/kolébka se třese → kůň, mutace s efektem | ⭐ |
| 11 | **Zkrášlování** | učesat, ozdoby (mašle, korunka, deka), krása roste | ⭐ |
| 12 | **Upgrady stáje** | víc boxů, rychlejší šlechtění, víc mincí, cena + úroveň | ⭐ |

## 4. Kniha koní 📖
| # | Obrazovka | Co tam je | |
|---|---|---|---|
| 13 | **Obálka** | kožená kniha, název, 12/25 objeveno, tlačítko Otevřít | ⭐ |
| 14 | **Dvoustrana louky** | záložky luk na kraji, karty koní, neobjevení jako černý stín s „?“ | ⭐ |
| 15 | **Stránka koně** | velký portrét, popis (vtipný), kde chytit / recept, 3 razítka mutací | ⭐ |
| 16 | **Nový zápis!** | razítko „OBJEVENO“ přistane na stránku, fanfára | ⭐ |
| 17 | **Odměny za sbírku** | milníky 5 / 10 / 15 / 20 / 25 druhů, co dostaneš | 🔹 |

## 5. Návštěvy
| # | Obrazovka | Co tam je | |
|---|---|---|---|
| 18 | **Návštěva přichází** | král / princezna / farmář s bublinou přání, odpočet | ⭐ |
| 19 | **Vyber koně pro návštěvu** | tvoji koně seřazení podle toho, co návštěva chce | ⭐ |
| 20 | **Odměna od návštěvy** | spokojenost (hvězdy), mince, podkovy | ⭐ |

## 6. Peníze a progrese
| # | Obrazovka | Co tam je | |
|---|---|---|---|
| 21 | **Obchod** | gamepassy, balíčky podkov, lektvar štěstí **se šancemi v %** | 🔹 |
| 22 | **Rebirth** | co zůstane (Kniha), co zmizí, multiplikátor, potvrzení | 🔹 |
| 23 | **Odemknout louku** | cena, náhled louky, Odemknout | ⭐ |

## 7. Systém
| # | Obrazovka | Co tam je | |
|---|---|---|---|
| 24 | **Načítání** | logo, kůň běží, tip | ⭐ |
| 25 | **Tutorial** | šipka + bublina „Jdi k portálu“ | ⭐ |
| 26 | **Potvrzení** | obecný dialog Ano / Ne (prodat koně, rebirth) | ⭐ |
| 27 | **Nastavení** | hudba, zvuky, kvalita | 🔹 |
| 28 | **Dev menu** | dát mince, dát koně, přeskočit čas (jen pro tebe) | ⭐ |

## 0. Komponenty (udělat první)
Tlačítka (velké, malé, zamčené), panel, záhlaví panelu, křížek, karta koně (objevený / stín / mutace), ukazatel rychlosti a krásy, ikona mince, ikona podkovy, štítek vzácnosti.
