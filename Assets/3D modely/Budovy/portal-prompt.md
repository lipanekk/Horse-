# Portál – prompt (skill blender-asset-prompt-generator)

## 1. Vizuální záměr
Hranatá low-poly brána: kamenný oblouk se svítícím tyrkysovým vírem, dřevěné sloupy s kovovými obručemi,
šikmá stříška z trámů a zlaté podkovy. Reference: `Assets/Reference/Budovy/portal.png`.

## 2. Geometrie a mesh
Osa Z nahoru, průchod do -Y, origin uprostřed na zemi. Metry.
1. Osmiúhelníkový travnatý podstavec 9,2 × 7,2 m.
2. 3 kamenné schody (šířka 3,6 / 3,2 / 2,9 m, výška 0,28 m).
3. Oblouk: 7 klenáků po půlkruhu (střed Z 3,1, vnitřní poloměr 1,75, vnější 2,45) + 2 bloky ostění na každé straně.
4. Vír: 16boký elipsový disk 3,56 × 4,3 m + 5 spirálových ramen (kosočtverečný průřez).
5. Sloupy 0,95 × 0,95 × 5 m, 2 kovové obruče, kovová patka, kamenná hlavice (mírně pootočená).
6. Stříška: 2 páry šikmých trámů ke hřebeni Z 6,7 m, vzpěry, pětiúhelníkový štítek.
7. 3 podkovy (U loft se 4 hřebíky), kameny, trsy trávy.
Rozpočet: max 3000 trojúhelníků.

## 3. Spatial description
~9,2 × 7,2 m, výška ~7,1 m. Symetrie podle X, kamenné hlavice pootočené zrcadlově.

## 4. Materiály a barvy (vertex colors)
- kámen `#8E8C9A` / `#A6A4B2` / `#7A7886`, dřevo `#8B4A26` / `#A35A2E`, kov `#55555E`
- podkovy `#F2B530`, hřebíky `#CFCFD6`, tráva `#6CC04A` / `#3E9A2E`
- vír `#2FE0D0`, `#A8FFF2`, `#17B39E` = samostatný mesh `portal_Glow` (v Robloxu Neon)

## 5. Blender krok za krokem
Kvádry, lofty, prizma štítku → join (vír zvlášť) → Recalculate Outside → bake do `Col` → kontrola trojúhelníků.

## 6. Export
FBX, global scale 1.0, Forward -Z, Up Y, Apply Unit, Triangulate, Smoothing Face, sRGB → `Assets/3D modely/Budovy/portal.fbx`.
