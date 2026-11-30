# EPDB Menedzser és EPDB Betekintő

## Két önálló Windows-program – 2.7.4

[**EPDB Menedzser 2.7.4 – Windows x64**](https://github.com/baloghim/beerkezett_posta_kezeles/releases/download/v2.7.4/EPDB-Manager-Windows-x64.zip)

[**EPDB Betekintő 2.7.4 – Windows x64**](https://github.com/baloghim/beerkezett_posta_kezeles/releases/download/v2.7.4/EPDB-Betekinto-Windows-x64.zip)

A **Menedzser** a teljes dokumentumkezelő: kicsomagolás, munkamappa, törlés és helyi feldolgozottsági jelölés. A **Betekintő** a napi ZIP-eket és azok PDF-jeit közvetlenül böngészi, nyomtatja és egyenként menti; munkamappát nem használ. Külön EXE, saját beállítások és példányvédelem, közös ZIP/PDF-, téma- és felületi komponensek. Mindkettő önállóan és egymás mellett is futtatható.

[Betekintő használata, képernyőkép és fejlesztési útmutató](docs/BETEKINTO.md)

Az alábbi Menedzser-funkciók változatlanul elérhetők a Menedzserben.


Magyar nyelvű, helyben futó Windows-alkalmazás a Magyar Posta napi EPDB ZIP-csomagjainak kezeléséhez, a munkamappa PDF-jeinek megtekintéséhez és nyomtatásához. Nincs dokumentumfeltöltés, telemetria vagy külön szerver.

Az EPDB Menedzser 12, futás közben váltható belső ikontémát kínál: **Crystal SVG, Nuvola, KDE Modern Classic, Papirus, We10X, Oxygen, Win10Sur, Oxylite, WhiteSur, Diagonal, Modern Office Day, SE98** (Beállítások → Megjelenés → Ikontéma). A választás a meglévő settings.json fájlban marad meg; a Felületi stílus külön választható, az EXE saját ikonja állandó. [Eredet, licencek és fallback](docs/ICON-THEMES.md), [összehasonlító kép](docs/icon-theme-comparison.png).

Az új indítóképernyő korai visszajelzést ad, a hálózati betöltés a főablak után, háttérben fut. A munkamenetenkénti példányvédelem a külön mappákból indított 2.4-es és újabb másolatokat is összefogja. [Mérések, példányvédelem és tesztelés](docs/STARTUP.md). Az alsó lista felirata Dátum; a dátumok képzése és rendezése változatlan.

## Windows letöltés

**[EPDB Menedzser 2.7.4 – Windows-verzió letöltése](https://github.com/baloghim/beerkezett_posta_kezeles/releases/download/v2.7.4/EPDB-Manager-Windows-x64.zip)**

**A 2.6.3 Windows-kiadás elkészült és letöltéssel ellenőrizve van.** Windows XP Luna Blue, mind a 12 meglévő ikontémával. 188 sikeres Windows-teszt, nyolc csomagolt EXE-futtatás 160 sikeres funkcionális ellenőrzéssel, 12 indítási tesztcsoport, Blue és Luna 125/150%-os Qt-skálázási próbája. A ZIP SHA-256 és CRC-vizsgálata hibátlan. [Kiadásellenőrzés, képek, méret/indulás és célgépes korlátok](docs/RELEASE-2.6.3.md).

## Névhelyesbítés (2.7.4)

Az alkalmazások neve **EPDB Menedzser** és **EPDB Betekintő**. Az új Windows EXE-k és ZIP-ek EPDB néven készülnek. A meglévő `%APPDATA%\EDPD` és `%APPDATA%\EDPD-Betekinto` profilok, helyi és közös feldolgozottsági jelzők, valamint a példányvédelem továbbra is használhatók. A 2.7.3-ig megjelent csomagok a korábbi EDPD néven érhetők el.

## Látható kijelölések a Betekintőben (2.7.3)

A kijelölt napi ZIP-csomag és PDF-dokumentum teljes sora megtartja a felületi stílus kijelölési színét, amikor a fókusz átkerül a másik listára.

## A Betekintő felülete (2.7.2)

Az alapértelmezett elrendezés több helyet ad a PDF-nézetnek. A két lista négy oszlopában középre kerültek az értékek, a Névjegy az eszköztár jobb széléről nyílik, a forrásarchívum hibasávja pedig csak üzenet esetén látható.

## PDF-mentési mappa (2.7.1)

Mindkét alkalmazás a Windows aktuális Dokumentumok mappájából indítja a PDF-mentést. A **Beállítások → Alapértelmezett PDF-mentési mappa** mezőben alkalmazásonként másik mappa választható. A mező törlésével visszaáll a Dokumentumok mappa követése. Az egyes mentéseknél külön célmappa is megadható.

## Közös munkamappa a Menedzserben (2.7.0)

A **Beállítások** ablakban az **Ideiglenes munkamappa** alatt jelölje be az **Ez egy közös mappa** négyzetet. Az ugyanazt a munkamappát használó munkatársak a **Feldolgozva** oszlopban közös állapotot látnak. Mások változásai a következő, 15 másodpercenkénti ellenőrzéskor jelennek meg. A nézet kézzel is aktualizálható a **Frissítés** gombbal. A beállítás alapértelmezésben ki van kapcsolva, és mentéskor újraindítás nélkül lép életbe. A helyi és a közös jelzők külön tárolódnak. A mappaútvonalak, a megjelenés és a többi beállítás a saját profilban maradnak.

A munkamappa gyökerében az `.edpd-processed.json` tárolja a közös jelzőket, az `.edpd-processed.bak` pedig az előző érvényes állapotot. Első bekapcsoláskor, ha egyik állomány sem létezik, a Menedzser üres közös állapotot hoz létre. A már működő közös módban váratlanul eltűnt állomány hibát jelez. Az `.edpd-operation.lock` állandó zárolási fájl, amelyet a futó alkalmazások közös használata közben tilos törölni. A Menedzser PDF-törlő és munkamappa-ürítő műveletei megőrzik ezeket a technikai állományokat. A Betekintő a saját, külön beállításaival működik.

Windows alatt az állapot és a mentése **Hidden** (rejtett) és **Read-only** (írásvédett) attribútumot kap. Zárolt csere idejére a Menedzser szükség szerint oldja az írásvédelmet és ellenőrzi a visszaállítását. Az attribútumok a véletlen módosítás ellen nyújtanak védelmet. A hozzáférést az SMB-megosztási és fájlrendszer-jogosultságok szabályozzák. A munkatársaknak olvasási, létrehozási, írási, attribútum-módosítási, átnevezési és törlési jogosultság szükséges a munkamappában, valamint az SMB-kiszolgálón működő fájlzárolás. A forrásarchívumhoz olvasási hozzáférés elegendő. A közös azonosító a dátumból, a ZIP-nevekből és a PDF-bejegyzések metaadataiból készül, ezért a forrásarchívum meghajtóbetűjeles és UNC-útvonalán azonos.

Sérült vagy hiányzó elsődleges állomány esetén, ha a mentés érvényes, a Menedzser felkínálja a **Közös jelzők helyreállítása…** lehetőséget. A jóváhagyott helyreállításkor a sérült példányt lehetőség szerint `.edpd-processed.damaged` néven őrzi meg. Ha a mentés is sérült vagy hiányzik, a jelölések írása szünetel. Ilyenkor a megosztás kezelője ellenőrizze az állományokat és a jogosultságokat, majd a Menedzserben kattintson a **Frissítés** gombra.

## Újdonság a 2.6.6 változatban

A PDF-oldal képe stabil marad, amikor lapozáskor vagy átméretezéskor görgethetővé válik. Az alapértelmezett nézet a „Szélesség”.

## Újdonság a 2.6.5 változatban

A Menedzser Feldolgozva oszlopában csak a feldolgozott napok zöld pipái látszanak. A többi cella üres. [A futó Menedzser képernyőképe](docs/manager-2.6.5-table.png)

## Újdonság a 2.6.4 változatban

Az új Menedzser-profilok Windows XP Luna Blue felülettel és SE98 ikonokkal indulnak. A napi ZIP-táblázatban a PDF-ek száma középre igazított, a feldolgozottság külön ikonos oszlopba került, a teljesen kicsomagolt sorok pedig félkövérek.

[A Menedzser képernyőképe](docs/manager-2.6.4-table.png) · [Állapotikonok összehasonlítása](docs/processed-icon-comparison.png) · [Ikonforrások és licencek](docs/PROCESSED-ICONS.md)

## Újdonság a 2.6.3 változatban

Választható **Windows XP Luna Blue** felület: Beállítások → Megjelenés → Felületi stílus. Krémszínű eszköztárak, királykék panelcímek, klasszikus domború gombok, narancsos kiemelés és zöld folyamatjelző. Mind a 12 ikontéma használható; a korábbi Qt- és Longhorn-megjelenések teljesen visszaállíthatók. Nincs új grafikai rendszerfüggőség vagy XP-ből másolt témacsomag.

[Használat és tényleges alkalmazásképek](docs/XP-LUNA.md) · [Luna–Longhorn összehasonlítás](docs/xp-luna-theme-comparison.png).

## Újdonság a 2.6.2 változatban

Az **SE98** választható a Beállítások → Megjelenés → Ikontéma listában. 18 saját szerep, a szélességigazításhoz Crystal-helyettesítés; a többi téma és a dokumentumkezelés megmaradt. A kiválasztás újraindítás nélkül érvényes és megőrződik. [Aktuális forrás-/licencadatok és a 13 jelölt állapota](docs/ICON-THEME-AUDIT-2.6.2.md).

## Újdonságok a 2.6.1 változatban

A Megjelenés csoportban két választó maradt: **Felületi stílus** és **Ikontéma**. Az első a telepített Fusion/Windows/Vista gyári stílusokat és a Longhorn Blue/Slate változatot tartalmazza. Gyári stílusra visszaváltva a Longhorn dekoráció teljesen megszűnik. A korábbi beállítások átvétele automatikus; a mentés azonnal érvényes, a Mégse változatlanul hagyja a megjelenést.

Színes Papirus és We10X főikonok, hat új, valódi upstream ikontéma. [Mind a 13 jelölt forrás- és licencvizsgálata, pontos fallbackek](docs/ICON-THEME-AUDIT-2.6.1.md). [A hat főikon mind a 11 témával](docs/icon-toolbar-comparison.png). A Nuvola és KDE Modern Classic korábbi ikonválasztása megmaradt.

## Újdonságok a 2.6 változatban

Választható **Longhorn Blue** és **Longhorn Slate** felület: Beállítások → Megjelenés → **Felületi stílus**. Fényes, kék-ezüst vagy kékesszürke eszköztárak és panelcímek, egységes táblázatok és párbeszédablakok. A gyári Qt-stílusra ugyanebben a választóban lehet visszaváltani; az ikontéma ettől független. Az alkalmazás három panelje, tényleges oszlopai és dokumentumkezelési működése megmaradt.

[Használat, megvalósítás és tényleges alkalmazásképek](docs/LONGHORN.md)

![Longhorn és gyári Qt összehasonlítás – tényleges alkalmazásképek](docs/longhorn-theme-comparison.png)

## Újdonságok a 2.5 változatban

- Egységes felhasználói név: **EDPD Menedzser** a címsorban, a Névjegyben, az indítóképernyőn és az indulás alatti második indítás jelzésében. Az EXE fájlneve, az alkalmazásikon, a példányzár és a `%APPDATA%\EDPD\settings.json` útvonal változatlan.
- PDF-lapozáskor minden irányban az új oldal teteje látszik, vízszintes túllógásnál a bal széltől. A kézi nagyítás és a kiválasztott Szélesség/Teljes oldal mód megmarad. A görgetés visszaállítása nem rendereli újra a PDF-et.
- A fő eszköztár feliratai a rendszer alapbetűjénél **2 ponttal nagyobbak**; például 9 pontos Windows-alapnál 11 pontosak. A PDF-eszköztár és a dokumentumlisták betűmérete változatlan.
- A Szélesség és Teljes oldal gombok közötti további **6 pixeles térköz** ugyanazt a ritmust követi, mint a Nyomtatás és PDF mentése között. A jobb oldali vezérlők működése és ikon–szöveg távolsága megmaradt.

## A 2.3-ban bevezetett, megőrzött funkciók

- 40 pixeles fő eszköztár, kisebb PDF-eszköztár. Félkövér, kissé nagyobb panelcímek, kényelmesebb táblázatsorok. A gyári Qt-stílusok megmaradtak; csak Longhorn mellett aktív a dekoratív QSS.
- Arányos, kézzel átméretezhető oszlopok. Kiindulóarányok fent: 18/44/10/28%. Lent: **Dátum – Fájlnév – Méret**, 21/64/15%, olvashatóságot védő minimális szélességekkel. A Dátum az eredeti ZIP dátuma (`ÉÉÉÉ.HH.NN.`); a sorrend dátum szerint csökkenő, azon belül fájlnév szerint növekvő. Ismeretlen és többértelmű eredet a dátumos tételek után marad. A munkamappa továbbra is kizárólag a célmappa közvetlen PDF-jeiből áll; a felső kijelölés nem szűri.
- A További forráskeresés gomb csak további ZIP-ek esetén látszik, a keresés végén eltűnik.
- A kicsomagolás külön **modális folyamatablakban** fut, Crystal ikonnal, dátummal, valós fájlszámmal és Mégse gombbal. A Qt eseményciklusa működik, a főablakot a művelet fogja.
- Először az összes szükséges PDF ellenőrzött ideiglenes területre kerül, biztonsági másolatokkal; utána ellenőrzött véglegesítés következik. Megszakítás és hiba esetén a saját új fájlokat visszavonjuk, a felülírtak eredeti tartalmát helyreállítjuk. A hálózati zár a teljes művelet alatt megmarad. Részleges helyreállításnál a program név szerint jelzi a problémákat és megőrzi a naplót/másolatokat. [Helyreállítás és korlátai](docs/RECOVERY.md).
- A PDF-eszköztár Szélesség, Teljes oldal és Nyomtatás gombjai ikont és feliratot is mutatnak. Az új **PDF mentése** az eredeti, teljes PDF bájtjait menti, nem a renderelt képet; ZIP-betekintésből is működik. A Mentés másként az eredeti nevet ajánlja, megerősítteti a felülírást, és atomikus `QSaveFile` írást használ. A forrásarchívumba és a munkamappába nem exportálhat, így ezek állapotát nem módosítja.
- A napi lista célzott jobb gombos menüje **Feldolgozva / Feldolgozás visszavonása** helyi jelölést ad. Tárolás: `%LOCALAPPDATA%\EDPD\local-state\processed.json`; nincs közös hálózati állapotmappa. Az azonosító a forrásmappát és a napi csomagot is tartalmazza. A teljes zöld sor elsőbbséget élvez a félkövér jelzéssel szemben, az állapotoszlop a tényleges kicsomagoltságot is mutatja. A jelölés nem végez PDF-műveletet, és új verzió telepítésekor is megmarad. A Betekintő képességkészlet nem engedi ezt a funkciót.


Frissítés előtt zárja be a futó korábbi példányt. A 2.4-es és újabb verziók azonos példányvédelmet használnak: a már futó régi ablak kerül előtérbe, ha azt még nem zárta be. A beállítások megmaradnak. A teljes ZIP-et új helyi mappába bontsa ki, az `_internal` mappát is tartsa meg. Python telepítése nem szükséges. A Windows buildet a meglévő [GitHub Actions workflow](https://github.com/baloghim/beerkezett_posta_kezeles/actions/workflows/windows-build.yml) készíti.

## Megőrzött alapműködés

- A Kicsomagolás gomb és a napi lista dupla kattintása ugyanazt a műveletet indítja. Egy kattintás csak kijelöl.
- Ha a kijelölt napból nincs PDF a célban, a kicsomagolás kérdés nélkül indul.
- Ha minden PDF jelen van, rövid tájékoztatást kap; nincs új kicsomagolás vagy felülírási ajánlat.
- Részleges adagnál megjelenik a meglévő és hiányzó fájlok száma. Választható a hiányzók kicsomagolása (alapérték), a meglévők felülírása vagy a Mégse.
- A folyamatjelző előkészítéskor/ellenőrzéskor határozatlan, PDF-feldolgozáskor a tényleges darabszámot mutatja. A művelet háttérszálon fut; a főablakot a modális ablak fogja. A sikeres kicsomagolás eredménye a státuszsorban jelenik meg.
- Közös hálózati jelölési rendszer továbbra sincs. A régi `shared_data` kulcsot betöltéskor figyelmen kívül hagyjuk, új mentésbe nem kerül. A korábbi hálózati mappát és fájljait nem töröljük és nem nyitjuk meg.
- Valódi Crystal Remix ikonok: 40 pixeles fő eszköztár, kisebb 22 pixeles PDF-eszköztár, ZIP/PDF-listaikonok és hétméretes EDPD ICO. [Ikonforrások, licencek és módosítások](docs/ICONS.md).
- Az egységes felületi stílusválasztóban a `WindowsVista` megjelenített neve **Vista**, a tárolt tényleges stílusnév változatlan. A választékot a `QStyleFactory.keys()` adja. Sikeres mentés után azonnali váltás; Mégse esetén nincs módosítás. Hiányzó stílusnál Fusion az alapérték. Gyári stílus mellett nincs dekoratív QSS.

![A ténylegesen beépített ikonok](docs/icon-comparison.png)

## Mappák és munkafolyamat

| Beállítás | Alapérték |
| --- | --- |
| Forrásarchívum – kizárólag olvasás | `H:\PostaEDPB\10_Komárom-Esztergom megye` |
| Ideiglenes munkamappa | `G:\Igazgatas\DMS_One\00_t_meghajtóról érkezők` |
| Napi ZIP-lista időszaka | 14 nap |
| Automatikus frissítés | 15 perc |

Az útvonalak a Beállításokban módosíthatók és tallózhatók. Meghajtóbetűjel és UNC-megosztás is használható. A forrás és cél legyen különálló, egyik sem lehet a másik szülőmappája. A program nem hozza létre automatikusan ezeket. A forrásban soha nem végez próbaírást.

A bal felső **EPDB mappa tartalma** panel napi ZIP-eket és automatikus fájlállapotot mutat: Nincs kicsomagolva, Kicsomagolva (félkövér fekete), Részben kicsomagolva, Hibás csomag / Fájlütközés. A bal alsó **A munkamappa dokumentumai** panel kizárólag a célmappa közvetlen PDF-jeit mutatja. A felső kijelölés nem szűri a munkamappát és nem cseréli le az olvasott PDF-et. A három panel továbbra is méretezhető.

A ZIP-listában a 14/30/90/180 nap és Összes választható. A dátumszűrés ZIP-megnyitás előtt történik. Induláskor és automatikus/kézi frissítéskor nincs történeti háttérkeresés. A Forrásnap régebbi megfeleltetése külön a **További forráskeresés** gombbal kérhető, szüneteltethető. Ismeretlen eredetű PDF is olvasható és nyomtatható. Több találatnál „Több lehetséges nap” jelenik meg.

A jobb oldali PDF-betekintő minden új dokumentumot **Szélesség** nézetben nyit. A **Teljes oldal** külön választható. Lapozás, nagyítás, nyomtatási párbeszéd és a teljes PDF-oldalak nyomtatása megmaradt. ZIP-ből kicsomagolás nélküli betekintés a felső lista jobb kattintásos menüjével érhető el.

A **Kijelölt nap fájljainak törlése** kizárólag a kijelölt csomag ténylegesen jelen lévő PDF-jeire vonatkozik, megerősítés után. A **Munkamappa ürítése** minden közvetlen PDF-et törölhet, megerősítés után; más fájltípust, almappát és technikai állományt nem töröl. A forrásarchívum változatlan marad.

A helyi konfiguráció `%APPDATA%\EDPD\settings.json`, az index `%LOCALAPPDATA%\EDPD\zip-index` alatt található. Linuxon a felhasználói konfiguráció alá kerülnek.

## Többfelhasználós biztonság és teljesítmény

A `.edpd-operation.lock` operációsrendszer-szintű zár megmaradt kicsomagoláshoz és törléshez. A zárfájlt nem szabad törölni. A célállapotot a zár megszerzése után ismét ellenőrizzük; felülírás csak a jóváhagyott fájllistára és ellenőrzött fájlállapotra vonatkozhat. Változás esetén új megerősítés szükséges. Új fájl véletlen felülírását az atomikus létrehozás is megakadályozza.

A kicsomagolás előkészítése csak a kijelölt napi ZIP-et és a célmappát vizsgálja. Teljesen jelen lévő adagnál nincs teljes történeti ZIP-ellenőrzés. Tényleges írás és célzott törlés előtt azonban az összes nap névütközéseit ellenőrizni kell: hideg indexnél ehhez történeti tartalomjegyzék-olvasás is szükséges. Ezt nem távolítottuk el, mert különben a régebbi csomagokkal való ütközés nem zárható ki. Változatlan történeti ZIP-nél a mérettel/időbélyeggel ellenőrzött helyi index használható. PDF-tartalmat ekkor sem olvasunk. Ez háttérben, látható határozatlan folyamatjelzéssel fut.

A státusz fájlnév és méret alapján készül, nem tartalmi hitelességvizsgálat. Külső alkalmazások nem feltétlenül tartják tiszteletben a fájlzárat; művelet közben ne módosítsák a célmappát más programmal. Részletes átvételi próba: [Windows / SMB / nyomtatás](docs/WINDOWS-VALIDATION.md).

## Fejlesztés és ellenőrzés

Változatlan alap: Python **3.10**, PySide2 **5.15.2.1 / Qt 5.15.2**, PyMuPDF **1.23.26**. Windows buildhez Python **3.10.11 x64**. Nem történt Qt 6-ra váltás, nincs új futásidejű függőség.

```powershell
py -3.10 -m venv .venv
.venv\Scripts\python -m pip install -e ".[dev]"
.venv\Scripts\python -m edpd.main
$env:QT_QPA_PLATFORM = "offscreen"
.venv\Scripts\python -m pytest -q
.venv\Scripts\python -m PyInstaller --noconfirm --clean EDPD-Manager.spec
```

Linuxon: `QT_QPA_PLATFORM=offscreen .venv-qt5/bin/python -m pytest -q`. A meglévő izolált checkout használható; új Git worktree nem szükséges. A tesztek kizárólag szintetikus adatokat és ideiglenes mappákat használnak, éles NEAK-megosztáson nem végeznek műveleteket. Lefedik az 1000 ZIP-es szűrést, az önálló munkamappa-listát, a versenyhelyzeteket, a folyamatjelzést és a PDF-nyomtatást.

A csomagolt EXE önellenőrzése:

```bat
EPDB-Manager.exe --self-test --require-windows1607 --report "%USERPROFILE%\Desktop\EPDB-2.7.4-1607.json"
```

A Windows workflow natív DLL-auditot, EXE-ikonerőforrás-vizsgálatot, a csomagolt ikonfájlok összehasonlítását és az EXE húsz funkcionális önellenőrzését is végzi. A `v*` címkéhez sikeres build után Release-t készít. [Windows 1607 útmutató](docs/WINDOWS1607.md). A modern runner sikere nem helyettesíti a valódi 1607-es célgépes próbát; a korábban ott ellenőrzött 0.2.1 kiadás sikere az új változatot nem minősíti.

## Licencek

A projekt saját kódjára a jogtulajdonos még nem választott terjesztési licencet. A PySide2/Qt, PyMuPDF és PyInstaller feltételeit a [LICENSE](LICENSE) foglalja össze.

Crystal Remix: eredeti Crystal Project / Crystal Clear ikonok **Everaldo Coelho**, modern átdolgozás **Viet Dang (Đặng Việt Dũng)**, **GNU LGPL** (az upstream nem nevez meg verziót). Az eredeti README és licencszövegek a [licenses/crystal-remix](licenses/crystal-remix) alatt vannak. A színezett és kombinált alkalmazásikonok forrásait és az újragenerálást a [docs/ICONS.md](docs/ICONS.md) dokumentálja. A tároló PNG-állományokat tartalmaz, nem állítjuk, hogy ezek eredeti SVG-források.
