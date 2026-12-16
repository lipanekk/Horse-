# Stáj – prompt (skill blender-asset-prompt-generator)

## 1. Vizuální záměr
Hranatá low-poly stáj s červenou sedlovou střechou, hrázděním a 4 otevřenými stáními se senem.
Reference: `Assets/Reference/Budovy/staj.png`. Flat shading, jen vertex colors.

## 2. Geometrie a mesh
Osa Z nahoru, vstupy do stání koukají do -Y, origin uprostřed na zemi. Metry (1 stud = 0,28 m).
1. Travnatý podstavec 17,6 × 8 × 0,3 m.
2. Uzavřená část vlevo 3,5 × 4,2 × 3,4 m se štítem, oknem (4 tabulky) a lucernou.
3. 4 stání po 3 m: zadní stěna, přepážky, sloupy 0,32 m na kamenných patkách, vzpěry 45°, trám nahoře.
4. Dvířka 2,55 × 1,25 m s křížem (X) a panty, uvnitř kupka sena (osmiboký kužel).
5. Sedlová střecha 44°, hřeben Z 6 m, přesah 0,4 m, hřebenáč tmavší.
6. 3 vikýře s křížovým oknem a malou stříškou.
7. 2 žlaby s vodou, cedule se šipkou, keře, kameny, trsy trávy.
Rozpočet: max 3000 trojúhelníků.

## 3. Spatial description
Celkem ~17,6 × 8 m, výška 6,2 m. Asymetrie: uzavřená část jen vlevo (-X), cedule vpravo (+X).

## 4. Materiály a barvy (vertex colors, Col, Face Corner, Byte Color)
- desky `#E3B26C`, trámy `#C0702F`, tmavé detaily `#8C4A22`, vnitřek stání `#7E4521`
- střecha `#E8443A`, hřebenáč `#C9342C`, tráva `#5DBB3F`, kámen `#8F9095`
- seno `#F2B829`, voda `#3FA9F5`, sklo `#49B3F2`, kov `#2A2A2A`
- světlo lucerny `#FFD23F` = samostatný mesh `staj_Glow` (v Robloxu Neon)

## 5. Blender krok za krokem
Kvádry a lofty → join (svítící zvlášť) → Recalculate Outside (blender-face-orientation) → bake do `Col` (blender-roblox-vertex-bake) → kontrola počtu trojúhelníků.

## 6. Export
FBX, global scale 1.0, Forward -Z, Up Y, Apply Unit, Triangulate, Smoothing Face, colors sRGB → `Assets/3D modely/Budovy/staj.fbx`.
