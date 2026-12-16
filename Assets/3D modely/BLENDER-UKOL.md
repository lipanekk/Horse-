# Blender úkol – Horse (modelování přes Blender MCP)

Tohle je zadání pro Claude Code na Filipově PC s Blender MCP.
Pracuj sám, Filip je ve škole. Neptej se, rozhodni podle tohoto souboru.

## Styl (platí pro všechno)
- **Hranatý low-poly + trochu meme.** Velké ploché plochy, ostré hrany, flat shading.
- Hlavní vzor: `Assets/Reference/Kone/bily-kun-hranaty.png` (6 pohledů).
- Barvy jen přes **vertex colors** (žádné textury).
- Koně: 800–2000 trojúhelníků. Budovy: max 3000.
- Velikost koně: výška v kohoutku cca 1,6 m (v Robloxu ~5,5 studů).
- Oči: velké, výrazné (bílá + černá zornice + víčko). Výraz podle reference.

## Postup pro každý model
1. Otevři referenci (cesta v tabulce).
2. Vymodeluj podle ní (skill `blender-asset-prompt-generator` pro rozpis tvaru).
3. Oprav normály (skill `blender-face-orientation`).
4. Zapeč barvy do vertex colors a exportuj FBX (skill `blender-roblox-vertex-bake`).
5. Ulož `.blend` i `.fbx` do `Assets/3D modely/<skupina>/` a udělej render náhledu (`<nazev>-nahled.png`).

Když model nevyjde, zkus jednou znovu. Když ani pak, zapiš ho do sekce **Problémy** dole a jdi na další.

## Pořadí (priorita shora)

### 1. Základ (nejdřív, potřeba pro C1)
| # | Model | Reference | Soubor |
|---|---|---|---|
| 1 | Bílý kůň (základní kostra pro ostatní) | `Reference/Kone/bily-kun-hranaty.png` + `Kone/01-bily.png` | `Kone/01-bily` |
| 2 | Černý kůň | `Reference/Kone/cerny-kun-hranaty.png` + `Kone/02-cerny.png` | `Kone/02-cerny` |
| 3 | Šedý kůň | `Reference/Kone/03-sedy.png` | `Kone/03-sedy` |
| 4 | Stáj | `Reference/Budovy/staj.png` | `Budovy/staj` |
| 5 | Šlechtírna | `Reference/Budovy/slechtirna.png` | `Budovy/slechtirna` |
| 6 | Portál | `Reference/Budovy/portal.png` | `Budovy/portal` |

**Tip:** Bílého koně udělej pečlivě. Ostatní koně z něj vycházej (kopie + úprava tvaru), ať mají stejné proporce. Každý kůň ale musí mít **vlastní tvar** podle reference (paroží, hrb, ploutve…).

### 2. Ostatní koně (pořadí podle luk)
| # | Kůň | Reference |
|---|---|---|
| 7 | Hnědý (listí v hřívě) | `Kone/04-hnedy.png` |
| 8 | Mechový (mech, houbičky) | `Kone/05-mechovy.png` |
| 9 | Jelení (paroží, skvrny) | `Kone/06-jeleni.png` |
| 10 | Plavý (mušle) | `Kone/07-plavy.png` |
| 11 | Mořský (ploutve) | `Kone/08-morsky.png` |
| 12 | Perleťový (perly) | `Kone/09-perletovy.png` |
| 13 | Pískový (šátek) | `Kone/10-piskovy.png` |
| 14 | Kaktusový (bodliny, kytka) | `Kone/11-kaktusovy.png` |
| 15 | Velbloudí (hrb) | `Kone/12-velbloudi.png` |
| 16 | Bahenní | `Kone/13-bahenni.png` |
| 17 | Žabí (žabí oči a pusa) | `Kone/14-zabi.png` |
| 18 | Leknínový | `Kone/15-lekninovy.png` |
| 19 | Sněhový (šála) | `Kone/16-snehovy.png` |
| 20 | Ledový (krystaly) | `Kone/17-ledovy.png` |
| 21 | Jakový (dlouhá srst, rohy) | `Kone/18-jakovy.png` |
| 22 | Lávový (praskliny, plameny) | `Kone/19-lavovy.png` |
| 23 | Popelavý | `Kone/20-popelavy.png` |
| 24 | Parní (pára) | `Kone/21-parni.png` |
| 25 | Mrakový (křidélka) | `Kone/22-mrakovy.png` |
| 26 | Hvězdný (hvězdy) | `Kone/23-hvezdny.png` |
| 27 | Jednorožec (roh) | `Kone/24-jednorozec.png` |
| 28 | Duhový (legenda) | `Kone/25-duhovy.png` |

Cesty jsou od `Assets/Reference/`. Výstup do `Assets/3D modely/Kone/<stejné jméno>`.

### 3. Louky (jen kusy prostředí, ne celá mapa)
Z každé louky 3–5 typických objektů (strom, kámen, keř…). Reference v `Reference/Louky/`.
Výstup do `Assets/3D modely/Louky/<louka>/`.

## Svítící věci
Láva, hvězdy, portál, duhová aura: v Blenderu jen barva. Svícení se přidá až v Robloxu (Neon materiál / PointLight). Nech je jako **samostatný mesh**, ať jde v Robloxu dát Neon.

## Na konci
- Commit a push všeho (`.blend`, `.fbx`, náhledy).
- Do tabulky níže zapiš stav každého modelu.

## Stav
| Model | Stav | Poznámka |
|---|---|---|
| Kone/01-bily | ☑ hotovo | 1128 tris, 0,78×3,03×2,72 m; základ pro ostatní koně |
| Kone/02-cerny | ☑ hotovo | 1168 tris; ježatá hříva, hvězda na čele |
| Kone/03-sedy | ☑ hotovo | 1808 tris; světlé šestiúhelníkové skvrny |
| Budovy/staj | ☑ hotovo | předěláno podle skici mapy: 10 boxů, ulička s kobercem, šlechtírna za příčkou; 2896 tris, 82×42 studů; střecha zvlášť (staj_Strecha), lucerny staj_Glow |
| Budovy/slechtirna | ☑ hotovo | 2736 tris, 15,2×13,2×8 m; srdcové okno, stopky; lucerny jako slechtirna_Glow |
| Budovy/portal | ☑ hotovo | 1474 tris, 9,2×7,2×7,4 m; vír jako portal_Glow |
| Kone/04-hnedy | ☑ hotovo | 1224 tris; listy a větvičky v hřívě a ocasu |
| Kone/05-mechovy | ☑ hotovo | 1534 tris; mech, kapky, houbičky |
| Kone/06-jeleni | ☑ hotovo | 1668 tris; paroží, bílé skvrny |
| Kone/07-plavy | ☑ hotovo | 1252 tris; mušle a mořská hvězdice |
| Kone/08-morsky | ☑ hotovo | 1170 tris; pruhy, ploutve, rybí ocas |
| Kone/09-perletovy | ☑ hotovo | 1448 tris; pastelové plochy, perly |
| Kone/10-piskovy | ☑ hotovo | 1182 tris; červený šátek |
| Kone/11-kaktusovy | ☑ hotovo | 1292 tris; bodliny, kytka |
| Kone/12-velbloudi | ☑ hotovo | 1174 tris; hrb |
| Kone/13-bahenni | ☑ hotovo | 1478 tris; bahenní fleky a kapky |
| Kone/14-zabi | ☑ hotovo | 1540 tris; žabí oči nahoře, široká pusa |
| Kone/15-lekninovy | ☑ hotovo | 1400 tris; lekníny a lotosy, zavřené oči |
| Kone/16-snehovy | ☑ hotovo | 1256 tris; šála, růžové tváře |
| Kone/17-ledovy | ☑ hotovo | 1152 tris; krystalová hříva a krystaly na zádech |
| Kone/18-jakovy | ☑ hotovo | 1368 tris; dlouhá srst, rohy |
| Kone/19-lavovy | ☑ hotovo | 1632 tris; praskliny a plameny jako 19-lavovy_Glow |
| Kone/20-popelavy | ☑ hotovo | 1524 tris; šmouhy, jiskry jako 20-popelavy_Glow |
| Kone/21-parni | ☑ hotovo | 1242 tris; hříva a ocas z páry, obláčky |
| Kone/22-mrakovy | ☑ hotovo | 1458 tris; obláčky, křidélka |
| Kone/23-hvezdny | ☑ hotovo | 1912 tris; hvězdy a souhvězdí jako 23-hvezdny_Glow |
| Kone/24-jednorozec | ☑ hotovo | 1174 tris; zlatý roh, růžovo-fialová hříva |
| Kone/25-duhovy | ☑ hotovo | 1488 tris; duhová srst, zlatá kopyta, jiskry jako 25-duhovy_Glow |
| Louky/1-zelena-louka | ☑ hotovo | strom 156, kámen 44, keř 72, květiny 296, plot 78 tris |
| Louky/2-les | ☑ hotovo | smrk 98, houba 210, kmen 98, pařez 100 tris |
| Louky/3-plaz | ☑ hotovo | palma 214, mušle 80, hvězdice 100, kámen 44 tris |
| Louky/4-poust | ☑ hotovo | kaktus 304, skála 100, kulatý kaktus 172, kámen 44 tris |
| Louky/5-bazina | ☑ hotovo | mangrovník 228, leknín 148, orobinec 188, kámen 60 tris |
| Louky/6-hory | ☑ hotovo | smrk se sněhem 134, krystal 132, kámen se sněhem 88 tris |
| Louky/7-sopka | ☑ hotovo | lávový kámen 196, ohnivý krystal 132, čedičové sloupy 200, lávová louže 84 tris; láva a krystal jako _Glow |
| Louky/8-duhove-udoli | ☑ hotovo | růžový strom 156, fialový strom 156, krystal 132, kámen 132 tris |

## Problémy
(sem zapiš, co nevyšlo)
