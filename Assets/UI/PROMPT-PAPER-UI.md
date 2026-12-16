---
typ: prompt
pro: Claude Code (lokálně) + Paper MCP
hra: Horse
upraveno: 2026-12-16
---

# Prompt: UI hry Horse v Paperu

Zkopíruj všechno pod čarou do Claude Code. Spusť ho ve složce repa `Horse-` a měj otevřený Paper s připojeným MCP.

---

Jsi UI designer pro Roblox hru **Horse**. Navrhni celé UI v **Paperu** přes Paper MCP. Já ho pak budu ručně upravovat, takže dělej čisté, pojmenované vrstvy a komponenty, ne jeden plochý obrázek.

## Než začneš
1. Ověř, že máš nástroje Paper MCP. Když ne, zastav se a řekni mi to.
2. Přečti si v repu:
   - `Horse.md` – brief hry (koně, louky, návštěvy, měny)
   - `Assets/UI/UI-SEZNAM.md` – seznam všech obrazovek
   - `Assets/Reference/Styl/` a `Assets/Reference/Kone/bily-kun-hranaty.png` – styl
   - `Assets/3D modely/Kone/*-nahled.png` – náhledy všech 25 koní (portréty do Knihy a karet)
3. Napiš mi plán stránek v Paperu (3–5 řádků) a pak rovnou pokračuj.

## O hře (krátce)
Chytáš divoké koně na 8 loukách, šlechtíš z nich nové druhy a sbíráš je do **Knihy koní**. Měny: **mince** a vzácné **zlaté podkovy**. Koně mají **rychlost** a **krásu**. Hříbě může zmutovat: **zlatá / duhová / svítící**. Návštěvy: král, princezna, farmář.

## Styl
- **Hranatý low-poly + trochu meme**, veselá nálada. UI má působit jako vyřezané z barevných bloků: tlusté okraje, ploché barvy, krátký stín pod tlačítky (3D „cvak“ efekt), žádné rozmazané gradienty ani skleněný efekt.
- Rohy lehce zaoblené (8–12 px), ne bubliny.
- **Font:** nadpisy Luckiest Guy nebo Fredoka (bold), text Fredoka. Jde to přepnout v Robloxu na FredokaOne.
- **Paleta (návrh, uprav podle referencí):**
  - tráva `#6BBF3B`, tmavá tráva `#3E7D2A`
  - dřevo `#B9773E`, tmavé dřevo `#6E4222`
  - krém (panely) `#FFF3D6`
  - mince `#FFC93C`, podkova `#F28C28`
  - nebe `#5EC8F2`, červená stáje `#D9483B`
  - text tmavý `#3A2414`
- Vzácnost: Běžný šedá, Vzácný modrá, Epický fialová, Legendární duhová.
- Mutace: zlatá `#FFD700` lesk, duhová přechod přes barvy, svítící `#B8FF5E` záře.

## Pravidla pro Roblox
- Artboard **1280 × 720** (mobil na šířku). Hlavní hráči jsou na mobilu.
- Tlačítka min. **60 px** vysoká, text min. 18 px.
- Nic důležitého do horních 60 px (Roblox tam má své ikony) a ne do rohů.
- Každý panel má velký **křížek** vpravo nahoře.
- Česky, krátké texty (2–3 slova na tlačítku).
- Vrstvy pojmenuj anglicky ve stylu Robloxu: `Frame_Book`, `Btn_Close`, `Txt_Coins`, `Img_Horse`. Usnadní to přepis do Roblox Studia.

## Struktura v Paperu
Udělej tyto stránky (nebo sekce, podle toho, co Paper umí):

**0 – Komponenty**
Tlačítka (zelené hlavní, krémové vedlejší, šedé zamčené, malé ikonové), panel se záhlavím, křížek, karta koně ve 3 stavech (objevený / stín / mutace), ukazatel rychlosti a krásy (podkůvky nebo pruh), ikona mince, ikona podkovy, štítky vzácnosti, toast. Vše jako znovupoužitelné komponenty.

**1 – HUD a chytání:** obrazovky 1–6 ze seznamu
**2 – Stáj:** 7–12
**3 – Kniha koní:** 13–17 (viz níže, tohle je nejdůležitější)
**4 – Návštěvy:** 18–20
**5 – Obchod a progrese:** 21–23
**6 – Systém:** 24–28

U každé obrazovky ukaž hru v pozadí jen jako ztmavenou plochu (ne skutečnou scénu) a nahoře na artboardu malý popisek s číslem a názvem.

## Kniha koní (nejdůležitější)
Sběratelská kniha, hlavní důvod, proč hráč hraje. Má vypadat jako **opravdová stará kniha**, ne jako obyčejný seznam.
- **Obálka (13):** kožená hnědá vazba, zlaté kování v rozích, podkova uprostřed, nápis „Kniha koní“, pod tím `12 / 25 objeveno` a pruh postupu. Tlačítko Otevřít.
- **Dvoustrana (14):** otevřená kniha přes skoro celou obrazovku, krémový papír, uprostřed hřbet. Na pravém kraji **8 barevných záložek**, jedna na každou louku (Zelená louka, Les, Pláž, Poušť, Bažina, Hory, Sopka, Duhové údolí), barvou odpovídají louce. Nahoře název louky a `3 / 4`. Karty koní v mřížce:
  - objevený kůň: portrét z `*-nahled.png`, jméno, rámeček v barvě vzácnosti
  - neobjevený: **černý stín koně** a velké „?“, jméno `???`
  - zmutovaný: malá ikonka mutace v rohu karty
  - Šipky pro listování vlevo a vpravo dole.
- **Stránka koně (15):** levá strana velký portrét, jméno, vzácnost, vtipný popis (1 věta, meme tón). Pravá strana: „Kde chytit“ (louka + ikonka minihry) nebo **recept** (`Bílý + Mořský`, neobjevený recept jako `??? + ???`), rychlost a krása, a **3 kulatá razítka mutací** (zlatá, duhová, svítící). Nezískané razítko je jen prázdný obrys.
- **Nový zápis (16):** popup nad otevřenou knihou, velké červené razítko „OBJEVENO!“ šikmo přes stránku, konfety, tlačítko Super!
- **Odměny (17):** cesta s milníky 5 / 10 / 15 / 20 / 25 druhů a odměnami.

Použij těchto 25 koní (soubory v `Assets/3D modely/Kone/`): Bílý, Černý, Šedý, Hnědý, Mechový, Jelení, Plavý, Mořský, Perleťový, Pískový, Kaktusový, Velbloudí, Bahenní, Žabí, Leknínový, Sněhový, Ledový, Jakový, Lávový, Popelavý, Parní, Mrakový, Hvězdný, Jednorožec, Duhový. Louku a recept vezmi z `Horse.md`; když tam kůň chybí, vymysli rozumný a označ ho 🤖.

Když neumíš do Paperu vložit lokální obrázek, dej na jeho místo šedý obdélník s názvem souboru.

## Postup
1. Nejdřív stránka **0 – Komponenty**. Pošli mi screenshot a počkej na moje „ok“.
2. Pak **3 – Kniha koní** (13–16). Screenshot, počkej na „ok“.
3. Pak zbytek po stránkách, po každé stránce krátké shrnutí (co je hotové, co chybí).
4. Nakonec zapiš do `design.md` paletu, fonty, velikosti a pravidla, které jsi opravdu použil.

## Co NEdělat
- Žádné malé písmo ani malá tlačítka.
- Žádné gradienty a stíny všude (jen „cvak“ stín pod tlačítky).
- Nepřidávej obrazovky, které nejsou v seznamu. Nápady mi napiš na konec.
- Obchod: u lektvarů vždy ukaž šance v %.
