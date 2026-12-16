# Černý kůň – prompt (skill blender-asset-prompt-generator)

## 1. Vizuální záměr
Hranatý low-poly kůň s trochou meme výrazu (velké oči, přivřená víčka, úšklebek), flat shading.
Reference: `Assets/Reference/Kone/cerny-kun-hranaty.png + Kone/02-cerny.png`, styl `Assets/Reference/Kone/bily-kun-hranaty.png`.
Typické rysy: černá srst, světle šedá kopyta, ostrá ježatá hříva nahoru, bílá hvězda na čele, zamračený výraz

## 2. Geometrie a mesh
Osa: Z nahoru, kůň kouká do -Y, origin mezi kopyty na zemi (0,0,0). Jednotky metry (1 stud = 0,28 m).
1. Trup: loft 6 osmiúhelníkových prstenců podél Y (0,85 → -0,82 m), šířka 0,72–0,76 m, výška 0,64–0,72 m, střed Z 1,22–1,27.
2. Krk: loft 3 osmiúhelníků od hrudi (0,-0,5,1,35) k hlavě (0,-0,86,2,08), dopředu a nahoru.
3. Hlava: loft 5 osmiúhelníků od týla (Y -0,78) k čumáku (Y -1,57), čumák hranatý a mírně širší.
4. Uši: 2 čtyřboké jehlany, výška 0,36 m, mírně ven.
5. Nohy: 4× loft 4 osmiúhelníků (stehno → koleno → spěnka), přední Y -0,5, zadní Y +0,5, X ±0,2.
6. Kopyta: 4× osmiboký hranol 0,27 × 0,3 × 0,19 m.
7. Hříva: 6 plochých kosočtverečných čepelí podél krku, střídavě vlevo/vpravo, + ofina 3 čepele.
8. Ocas: 4 čepele z kořene (0,0,86,1,42) do vějíře dozadu a dolů.
9. Oči: ovální disky 0,17 × 0,19 m, zornice, víčko (půlkruh v barvě srsti), obočí (tenký kvádr pod úhlem 20°).
10. Nozdry: 2 tmavé kvádříky na čele čumáku. Pusa: tenká trubka po boku čumáku (úsměv, vlevo stočený).
Rozpočet: 800–2000 trojúhelníků.

## 3. Spatial description
Výška v kohoutku ~1,6 m, celková výška po špičky uší ~2,7 m, délka ~2,7 m s ocasem.
Symetrie podle osy X kromě: hříva střídá strany, úsměv je vlevo (+X) stočený víc.

## 4. Materiály a barvy (vertex colors)
Color Attribute `Col` (Face Corner, Byte Color), každá plocha jedna barva:
- srst: `#2B2B2D`
- čumák: `#323234`
- kopyta: `#9A9A9A`
- hvězda: `#F2F2F2`
- oči: `#FFFFFF`
- obočí/pusa: `#0E0E0E`

## 5. Blender krok za krokem
1. Lofty dílů (bmesh/from_pydata), flat shading.
2. Oči, nozdry a pusa přes ray cast na povrch hlavy.
3. Join všech dílů (svítící díly zvlášť jako `_Glow`).
4. Face orientation: Recalculate Outside (skill blender-face-orientation).
5. Bake barev materiálů do `Col` (skill blender-roblox-vertex-bake).
6. Kontrola počtu trojúhelníků.

## 6. Export
FBX: global scale 1.0 (metry), Forward -Z, Up Y, Apply Unit, Triangulate, Smoothing Face, colors sRGB.
Soubor: `Assets/3D modely/Kone/02-cerny.fbx`. V Robloxu: `UsePartColor = false`.
