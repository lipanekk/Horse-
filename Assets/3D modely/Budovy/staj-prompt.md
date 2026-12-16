# Stáj – prompt (skill blender-asset-prompt-generator)

## 1. Vizuální záměr
Hranatá low-poly stáj podle skici mapy (`Assets/Reference/Mapa/mapa-skica.jpg`, plán `mapa-plan.png`):
10 boxů (5 a 5) podél uličky s červeným kobercem, na konci za příčkou šlechtírna. Vzhled podle
`Assets/Reference/Budovy/staj.png`: červená sedlová střecha, hrázdění, vikýře. Flat shading, jen vertex colors.

## 2. Geometrie a mesh
Osa Z nahoru, vchod v -X, šlechtírna v +X. Origin (0,0,0) = střed vchodu na úrovni podlahy (stejně jako MAPA-PLAN).
Metry, 1 stud = 0,28 m. Rozměry ve studech:
1. Podlaha 82 × 42, stěny výška 14, tloušťka 1. Vchod 12 široký bez dveří.
2. Ulička 12 široká (Y −6 až 6). Koberec 8 × 61 se zlatým lemem, končí u příčky.
3. Boxy 01–05 (Y+) a 06–10 (Y−): 12 × 14 každý, přepážky výška 8, vepředu zídka výška 5
   s dvířky (X kříž), uvnitř sláma a kupka sena. Nad dvířky prázdná cedulka (číslo a jméno dá skript).
4. Příčka u X 61,5 s dveřmi 8 širokými přesně na konci koberce.
5. Šlechtírna X 62–81: dva zlaté podstavce A (Y+11) a B (Y−11), srdcové hnízdo se senem u zadní stěny,
   srdcové okno v zadní stěně.
6. Sedlová střecha, hřeben 26, přesah, 3 vikýře na straně Y−. Střecha je samostatný mesh `staj_Strecha`.
Rozpočet: max 3000 trojúhelníků.

## 3. Spatial description
Celkem 82 × 42 × 27 studů (~23 × 11,8 × 7,6 m). Symetrická podle osy X, kromě vikýřů (jen Y−).

## 4. Materiály a barvy (vertex colors, Col, Face Corner, Byte Color)
- podlaha `#C8894A`, šlechtírna `#D9A066`, boxy `#8B5A2B`, dvířka `#A8683A`
- koberec `#E53935`, lem a podstavce `#F2C230`, seno `#F2B829`
- desky `#E3B26C`, trámy `#B8692E`, kámen `#8F9095`, sklo `#49B3F2`, cedulky `#EAD3A6`
- střecha `#E04B3C`, hřebenáč `#C23A2E`
- světlo luceren `#FFD23F` = samostatný mesh `staj_Glow` (v Robloxu Neon)

## 5. Blender krok za krokem
Kvádry a hranoly → join na 3 objekty (staj, staj_Strecha, staj_Glow) → Recalculate Outside
(blender-face-orientation) → bake do `Col` (blender-roblox-vertex-bake) → kontrola počtu trojúhelníků.

## 6. Export
`Budovy/staj.fbx`, Forward −Z, Up Y, scale 1.0 (model v metrech), Triangulate, Smoothing Face, colors sRGB.
V Robloxu: `UsePartColor = false`. Střechu jde schovat (Transparency 1), když je hráč uvnitř.
Body pro skripty (MistoKone, Rodic_A/B, Hribe) dej jako neviditelné Party podle MAPA-PLAN.
