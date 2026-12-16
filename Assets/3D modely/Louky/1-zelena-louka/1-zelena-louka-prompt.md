# Zelená louka – kusy prostředí (skill blender-asset-prompt-generator)

## 1. Vizuální záměr
Hranaté low-poly kusy prostředí pro louku „Zelená louka“, flat shading, jen vertex colors.
Reference: `Assets/Reference/Louky/1-zelena-louka.png`.

## 2. Geometrie a mesh
Každý kus je samostatný objekt s originem uprostřed na zemi (Z nahoru), metry (1 stud = 0,28 m).
Tvary z osmibokých/šestibokých loftů, kuželů a kvádrů. Rozpočet do 1000 trojúhelníků na kus.

| Soubor | Trojúhelníky |
|---|---|
| `strom.fbx` | 156 |
| `kamen.fbx` | 44 |
| `ker.fbx` | 72 |
| `kvetiny.fbx` | 296 |
| `plot.fbx` | 78 |

## 3. Spatial description
Stromy 4–5 m, kameny 0,5–1 m, drobnosti 0,3–1,5 m. V `1-zelena-louka.blend` jsou kusy vedle sebe jen kvůli náhledu (FBX mají origin 0,0,0).

## 4. Materiály a barvy
Color Attribute `Col` (Face Corner, Byte Color), barvy podle reference. Svítící části (láva, krystaly) jsou samostatný mesh `<kus>_Glow` pro Neon v Robloxu.

## 5. Blender krok za krokem
Lofty a kvádry → join po kusech (svítící zvlášť) → Recalculate Outside (blender-face-orientation) → bake do `Col` (blender-roblox-vertex-bake).

## 6. Export
FBX po kusech, global scale 1.0, Forward -Z, Up Y, Apply Unit, Triangulate, Smoothing Face, sRGB → `Assets/3D modely/Louky/1-zelena-louka/<kus>.fbx`.
