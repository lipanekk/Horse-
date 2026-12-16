# Šlechtírna – prompt (skill blender-asset-prompt-generator)

## 1. Vizuální záměr
Hranatá low-poly červená stodola s mansardovou střechou, smetanovým lemováním, srdcovým oknem ve štítu
a velkými zlatými stopkami na zadní stěně (čas šlechtění). Reference: `Assets/Reference/Budovy/slechtirna.png`.

## 2. Geometrie a mesh
Osa Z nahoru, otevřená přední strana do -Y, origin uprostřed na zemi. Metry.
1. Osmiúhelníkový travnatý podstavec (poloměr 7,6 m).
2. Stěny 10 × 7 × 3,6 m (boční a zadní), přední štít jako pětiúhelník (mansarda) nad otvorem.
3. Mansardová střecha: 2 sklony na každé straně (zlom X ±3,6 m, Z 5,6 m), hřeben Z 6,9 m.
4. Srdcové okno: prizma z 14bodové srdcové křivky, rám smetanový, sklo modré, příčky.
5. Stopky: 12boký zlatý disk Ø 1,9 m, ciferník, 12 rysek, ručičky, korunka a 2 tlačítka.
6. Hnízdo ze sena v dřevěné ohrádce + 10 stébel.
7. Vrata se X po stranách, zábradlí, 2 okénka, 2 lucerny, truhlíky s květinami, balíky sena, keře, kupole, nášlapné kameny.
Rozpočet: max 3000 trojúhelníků.

## 3. Spatial description
~15 × 13 m (s podstavcem), výška 7,8 m. Symetrie podle X, kupole jen vlevo (asymetrie).

## 4. Materiály a barvy (vertex colors)
- stěny `#C93A3A`, vnitřek `#A82F30`, lemování `#F3E3C8`, trámy `#B8682E`, tmavé dřevo `#7E4521`
- střecha `#D9413D`, tráva `#6CC04A`, kámen `#A9A9AE`, seno `#F2BE2E`, zlato `#F2B12E`, sklo `#5FBDF2`
- květiny `#F07AA8` / `#FAFAF5` / `#F59A5A`, listy `#4CAF3A`
- světlo luceren `#FFD23F` = samostatný mesh `slechtirna_Glow`

## 5. Blender krok za krokem
Kvádry, prizmata a lofty → join (svítící zvlášť) → Recalculate Outside → bake do `Col` → kontrola trojúhelníků.

## 6. Export
FBX, global scale 1.0, Forward -Z, Up Y, Apply Unit, Triangulate, Smoothing Face, sRGB → `Assets/3D modely/Budovy/slechtirna.fbx`.
