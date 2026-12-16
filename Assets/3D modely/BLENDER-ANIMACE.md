# Blender úkol 2 – Horse: kostra a animace koní

Tohle je zadání pro Claude Code na Filipově PC s Blender MCP.
Pracuj sám, Filip je ve škole. Neptej se, rozhodni podle tohoto souboru.

## Cíl
Všech 25 koní z `Assets/3D modely/Kone/` dostane **stejnou kostru** a sadu **herních animací**.
V Robloxu pak jedna animace (např. chůze) funguje na všech koních.

## Proč v Blenderu, ne v Roblox Studiu
- Kostru a skinning (napojení meshe na kosti) Roblox Studio udělat neumí, to musí být z Blenderu.
- Animace čtyřnohého zvířete jsou v Blenderu jednodušší (Graph Editor, cykly, zrcadlení) a jdou udělat skriptem přes MCP.
- Roblox Studio se použije jen na import animací a drobné doladění.

## Pravidla
- Koně jsou modelovaní z bílého koně (`Kone/01-bily.blend`): stejné proporce, origin mezi kopyty na zemi, kouká do **-Y**, Z nahoru, metry.
- **Neměň tvar ani barvy koní.** Vertex colors (`Col`) musí po skinningu zůstat.
- Původní `.blend` a `.fbx` nepřepisuj. Nové soubory ukládej do nových složek (viz Výstupy).
- 30 fps. Cyklické animace: první snímek = poslední snímek.
- Max **4 kosti na vertex** (limit Robloxu), váhy normalizované.

## 1. Kostra (dělej na bílém koni)
Armature `KunRig`, kosti pojmenované přesně takto (stejná jména na všech koních):

| Kost | Rodič | Kde |
|---|---|---|
| `Root` | – | na zemi mezi kopyty (0,0,0), míří do -Y |
| `Hips` | Root | zadní část trupu |
| `Spine` | Hips | střed trupu |
| `Chest` | Spine | hrudník u předních nohou |
| `Neck1`, `Neck2` | Chest / Neck1 | krk ve 2 dílech |
| `Head` | Neck2 | hlava (uši, oči, hříva na hlavě) |
| `Jaw` | Head | čumák a pusa (na žraní a řehtání) |
| `Ear.L`, `Ear.R` | Head | uši |
| `Tail1`, `Tail2`, `Tail3` | Hips | ocas ve 3 dílech |
| `FrontLeg_Upper.L/R`, `FrontLeg_Lower.L/R`, `FrontHoof.L/R` | Chest | přední nohy |
| `BackLeg_Upper.L/R`, `BackLeg_Lower.L/R`, `BackHoof.L/R` | Hips | zadní nohy |

Celkem kolem 30 kostí. **L = +X, R = -X.** Na animování přidej IK na nohy (kopyta), ale do exportu jdou jen tyhle kosti (IK ovladače smaž nebo zapeč, viz krok 4).

## 2. Skinning (všech 25 koní)
1. Načti kostru z bílého koně do každého koně (stejné pozice kostí, protože proporce sedí).
2. Pokud se kůň tvarem liší (hrb, dlouhá srst), posuň jen pozice kostí, **jména nech**.
3. Automatic weights, potom oprav:
   - Hlava, oči, víčka, pusa jsou tuhé (100 % `Head`, pusa a čumák dole `Jaw`).
   - Kopyta jsou tuhá (100 % `FrontHoof`/`BackHoof`).
   - Hříva: na krku `Neck1/Neck2`, ofina `Head`.
4. **Doplňky dej celé na jednu kost** (ať se nedeformují):
   - paroží, rohy, roh jednorožce, kytka, šátek, šála → `Head` nebo `Neck1`
   - ploutve, krystaly na zádech, hrb, mušle, houbičky → nejbližší `Spine`/`Chest`/`Hips`
   - křidélka mrakového koně (22) → přidej kosti `Wing.L`, `Wing.R` (rodič `Chest`) a dej je jen tomuto koni
   - rybí ocas mořského koně (08) → `Tail1–3`
5. Svítící díly (`*_Glow`, koně 19, 20, 23, 25) zůstávají **samostatný mesh**, ale napoj je na stejnou kostru (Armature modifier + váhy), ať se hýbou s koněm.
6. Kontrola: ohni nohy, krk a ocas do krajních poloh. Nic se nesmí trhat ani propadat skrz trup.

## 3. Animace (na bílém koni, akce pojmenuj přesně)
| Akce | Délka | Smyčka | Co se děje |
|---|---|---|---|
| `Idle` | 4 s (120 sn.) | ano | dýchání (trup nahoru/dolů), mávnutí ocasem, cuknutí uchem, lehké kývnutí hlavou |
| `Walk` | 1 s (30 sn.) | ano | krok ve 4 dobách: levá zadní → levá přední → pravá zadní → pravá přední; hlava kývá do rytmu |
| `Gallop` | 0,6 s (18 sn.) | ano | cval, chvíli všechny nohy ve vzduchu, trup se vlní, ocas vlaje dozadu |
| `Eat` | 3 s (90 sn.) | ano | sklopit hlavu k zemi, žvýkání (`Jaw`), občas zvednout hlavu |
| `Happy` | 1,5 s (45 sn.) | ne | radost po chycení: poskočí, vzepne se na zadní, kývne hlavou, vrátí se do pózy `Idle` |
| `Scared` | 1 s (30 sn.) | ne | lekne se: hlava nahoru, uši dozadu, couvne (začátek útěku před chycením) |
| `Lie` | 3 s (90 sn.) | ano | leží v boxu ve stáji, nohy pod sebou, pomalé dýchání, občas mávne ocasem |

Pravidla animací:
- `Root` se **nehýbe dopředu** (pohyb dělá Roblox). Kopyta „kloužou“ na místě jako na běžícím pásu.
- Hranatý meme styl: pohyby klidně trochu přehnané a pružné (squash na dopadu, odraz).
- `Happy` a `Scared` končí ve stejné póze, jakou začíná `Idle`, ať navazují.
- Křidélka (22): ve `Walk` a `Idle` lehce mávají, v `Gallop` a `Happy` rychle.
- Ověř, že animace sedí i na koni s hrbem (12), jakovi (18) a žabím koni (14). Když se něco proboří, oprav váhy toho koně, ne animaci.

## 4. Export pro Roblox
Použij stejné měřítko a osy jako u FBX ve `export/` (skill `blender-roblox-vertex-bake`).
1. Před exportem zapeč animace na kosti (Bake Action, Visual Keying, Clear Constraints). IK ovladače do FBX nepatří.
2. **Koně s kostrou:** každý kůň = 1 FBX (mesh + `_Glow` mesh + armature, bez animací).
3. **Animace:** každá akce = 1 FBX z bílého koně (armature + mesh + jen ta jedna akce). Roblox Animation Editor načte jednu animaci z jednoho FBX.
4. Pro koně 22 navíc 1 FBX na každou akci s křidélky (`anim-22-<Akce>.fbx`).

## Výstupy
```
Assets/3D modely/Animace/
  kun-rig.blend                 ← bílý kůň s kostrou a všemi akcemi
  nahledy/<Akce>.mp4            ← krátké video každé animace (bílý kůň, boční pohled)
  nahledy/vsichni-kone-walk.mp4 ← všech 25 koní vedle sebe ve Walk (kontrola)
Assets/3D modely/Kone-rig/
  kun-XX-nazev-rig.blend        ← každý kůň s kostrou
Assets/3D modely/export-rig/
  kun-XX-nazev-rig.fbx          ← 25 koní s kostrou
  anim-Idle.fbx, anim-Walk.fbx, anim-Gallop.fbx, anim-Eat.fbx,
  anim-Happy.fbx, anim-Scared.fbx, anim-Lie.fbx
  anim-22-*.fbx                 ← animace s křidélky
```

## Pořadí
1. Kostra + skinning bílého koně.
2. `Idle` a `Walk` (potřeba hned do hry) + export + náhledy.
3. `Gallop`, `Eat`, `Happy`.
4. Skinning ostatních 24 koní (kontrola na videu `vsichni-kone-walk.mp4`).
5. `Scared`, `Lie`, křidélka koně 22.

Když něco nevyjde, zkus jednou znovu. Když ani pak, zapiš to do **Problémy** a jdi dál.

## Jak to pak dát do Robloxu (pro Filipa, až bude hotovo)
1. Studio → **3D Importer** → `export-rig/kun-01-bily-rig.fbx`. Vznikne model s kostmi.
2. **Animation Editor** → vyber koně → `...` → **Import → From FBX Animation** → `anim-Walk.fbx`.
3. Ulož animaci (Publish to Roblox) a zkopíruj si její ID.
4. Stejná animace funguje na všech koních, protože mají stejná jména kostí.
5. Ve skriptu: `AnimationController` + `Animator` v koni, `LoadAnimation` s ID.

## Na konci
- Commit a push všeho (`.blend`, `.fbx`, náhledy).
- Do tabulky níže zapiš stav.

## Stav
| Co | Stav | Poznámka |
|---|---|---|
| Kostra + skinning 01-bily | ☑ | `KunRig`, 25 kostí, max 3 kosti na vertex, váhy normalizované. Váhy počítá skript `Animace/kun_rig.py` (místo Automatic weights, ať jsou stejné u všech 25 koní): trup/krk/nohy/ocas plynule, hlava a kopyta tuhé, spodek čumáku a pusa `Jaw`, hříva `Neck1/Neck2`, ofina `Head` |
| Idle | ☑ | 0–120, smyčka: dýchání, mávnutí ocasem, cuknutí uchem, kývnutí hlavou |
| Walk | ☑ | 0–30, smyčka: LZ → LP → PZ → PP, hlava kývá 2× za krok |
| Gallop | ☑ | 0–18, smyčka: fáze ve vzduchu (sn. 13–18), vlnění trupu, ocas dozadu |
| Eat | ☑ | 0–90, smyčka: hlava u země, žvýkání `Jaw`, v půlce zvedne hlavu |
| Happy | ☑ | 0–45: poskok se skrčením, vzepnutí na zadní (řehtá), kývnutí, konec = začátek `Idle` |
| Scared | ☑ | 0–30: hlava nahoru, uši dozadu, couvne o 2 kroky, konec = začátek `Idle` |
| Lie | ☑ | 0–90, smyčka: nohy pod sebou, pomalé dýchání, mávne ocasem |
| Skinning koní 02–25 | ☑ | Všichni mají stejné tělo jako 01, kosti na stejných místech. Doplňky na jedné kosti (paroží, rohy, roh → `Head`; šála, šátek, mušle → `Neck1`; hrb, krystaly, houbičky → `Hips/Spine`). `_Glow` (19, 20, 23, 25) zvlášť, napojené na kostru. Kontrola 12, 14, 18 ve všech akcích: nic se neboří |
| Křidélka 22 | ☑ | `Wing.L/R` (rodič `Chest`) jen u 22. Idle, Walk, Eat, Lie lehce; Gallop, Happy, Scared rychle |
| Export FBX | ☑ | `export-rig/`: 25× `kun-XX-nazev-rig.fbx`, 7× `anim-<Akce>.fbx`, 7× `anim-22-<Akce>.fbx`. Osy a měřítko jako `export/`. Jen loc+rot (Roblox neumí scale kostí), IK zapečené a smazané. Ověřeno zpětným importem v Blenderu, v Roblox Studiu zatím ne |
| Náhledová videa | ☑ | `Animace/nahledy/`: 7 akcí (boční pohled) + `vsichni-kone-walk.mp4` |

## Problémy
Nic neselhalo.
