# -*- coding: utf-8 -*-
# Õppekeskkonna sisu: moodulid, teooria (mini-markdown), küsimused, ülesanded.

def _kontroll(ik10):
    w1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 1]
    w2 = [3, 4, 5, 6, 7, 8, 9, 1, 2, 3]
    j = sum(int(ik10[i]) * w1[i] for i in range(10)) % 11
    if j < 10:
        return j
    j = sum(int(ik10[i]) * w2[i] for i in range(10)) % 11
    return j if j < 10 else 0

def _ik(base):
    return base + str(_kontroll(base))

def _leia_teise_astmega():
    for k in range(1000, 9999):
        b = "390010" + str(k)
        w1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 1]
        if sum(int(b[i]) * w1[i] for i in range(10)) % 11 == 10:
            return b
    raise RuntimeError

IK1 = _ik("3900101123")
IK2 = _ik("4880512456")
IK3 = _ik(_leia_teise_astmega())
IK_VALE = IK1[:10] + str((int(IK1[10]) + 3) % 10)

MODULES = []

# ---------------------------------------------------------------- 1
MODULES.append({
"id": "m1", "nr": 1, "title": "Muutujad, sisend ja väljund", "prakt": "1. praktikum",
"theory": r'''
### Kuidas programm töötab
Python loeb faili **ülevalt alla, üks rida korraga** ja täidab iga rea. Thonnys kirjutad koodi, salvestad `.py` failina ja vajutad **F5**. Siin vajutad **Käivita** (või Ctrl+Enter).

```py
print("Tere!")
print(2 + 3)
print("2 + 3")
```

Jutumärkides olev tekst (**string**) trükitakse täpselt nii, nagu see on kirjutatud. Ilma jutumärkideta proovib Python avaldise välja arvutada.

### Muutuja on sildiga kast
`=` **ei ole** võrdus, vaid **omistamine**: arvuta välja paremal pool olev väärtus ja pane see vasakul pool nimetatud kasti. Kasti vana sisu kaob.

```py
loendur = 5
loendur = loendur + 1   # võta vana väärtus, liida 1, pane tagasi
print(loendur)
```

`#` järel olev tekst on **kommentaar** ja Python ignoreerib seda. Muutuja nimes võivad olla tähed, numbrid ja `_`, kuid nimi ei tohi alata numbriga. Pane nimed nii, et neist oleks aru saada: `toa_pikkus` on parem kui `a`, ja eksamil võetakse halbade nimede eest punkte maha.

### Andmetüübid
| Tüüp | Tähendus | Näide |
|---|---|---|
| `int` | täisarv | `22`, `-5` |
| `float` | ujukomaarv | `1.78`, `3.0` |
| `str` | tekst ehk string | `"Mari"`, `"22"` |
| `bool` | tõeväärtus | `True`, `False` |

`22` ja `"22"` on täiesti erinevad asjad: `5 + 5` annab tulemuseks `10`, aga `"5" + "5"` annab `"55"`. Kümnendmurrus kasutatakse **punkti**, mitte koma.

### Sisend: input()
`input()` tagastab **alati stringi**, ka siis, kui kasutaja sisestab numbri. Enne arvutamist tuleb see teisendada: `int()` täisarvuks, `float()` murdarvuks.

```py
pikkus = float(input("Sisesta toa pikkus (m): "))
laius = float(input("Sisesta toa laius (m): "))
pindala = pikkus * laius
print("Pindala on", pindala, "m²")
```

> Selles keskkonnas kirjutad sisendi enne käivitamist **Sisend** kasti. Iga rida on üks `input()`.

### Aritmeetika
| Tehe | Tähendus | Näide | Tulemus |
|---|---|---|---|
| `+ - *` | liitmine, lahutamine, korrutamine | `3 * 4` | `12` |
| `/` | jagamine, tulemus on alati float | `7 / 2` | `3.5` |
| `//` | täisarvuline jagamine | `7 // 2` | `3` |
| `%` | jagamise jääk | `7 % 2` | `1` |
| `**` | astendamine | `2 ** 3` | `8` |

Tehete järjekord on sama nagu matemaatikas: kõigepealt `**`, seejärel `* / // %` ja viimasena `+ -`. Kui kahtled, pane sulud. `//` ja `%` on kasulikud näiteks minutite teisendamisel tundideks:

```py
minutid_kokku = 140
tunnid = minutid_kokku // 60    # 2 täis tundi
minutid = minutid_kokku % 60    # 20 minutit jääb üle
print(tunnid, "h", minutid, "min")
```

### Ilus väljund
Kui paned stringi ette tähe `f`, saad muutujaid kirjutada loogeliste sulgude `{}` sisse. Kirje `:.2f` tähendab, et väljastatakse 2 kohta pärast koma. Eksamil tuleb murdarvud mõistlikult ümardada.

```py
pindala = 12.345678
print(f"Pindala on {pindala:.2f} m²")
print("Ümardatult:", round(pindala, 1))
```

### Moodul math
```py
import math
raadius = 0.8
print(f"Ümbermõõt: {2 * math.pi * raadius:.2f} m")
print(math.sqrt(16), math.log10(1000))
```

### Kolm veatüüpi
- **Süntaksiviga.** Python ei saa koodist aru ja programm ei käivitu üldse. Tavaliselt on puudu sulg, jutumärk või koma.
- **Täitmisaegne viga (erind).** Programm hakkab tööle, aga jookseb mingil real kokku, näiteks `int("abc")` või jagamine nulliga.
- **Loogikaviga.** Programm töötab, aga annab vale vastuse. Python ei hoiata selle eest, seega tuleb vastust ise kontrollida.

Veateates vaata kõige **alumist rida**, kus on vea tüüp, ja **reanumbrit**. Viga on enamasti sellel real või sellest vahetult eespool.
''',
"quiz": [
 {"q": "Mida trükib see programm?", "code": "print(17 // 5, 17 % 5, 17 / 5)",
  "opts": ["3 2 3.4", "3.4 2 3", "3 3 3.4", "3 2 3"], "a": 0, "run": True,
  "ex": "`17 // 5` on 3, sest 5 mahub 17 sisse 3 korda. `17 % 5` on jääk 2. `/` jagab tavaliselt ja annab tulemuseks 3.4."},
 {"q": "Mida trükib see programm?", "code": "x = \"4\"\ny = 2\nprint(x * y)",
  "opts": ["8", "44", "42", "Tekib viga: TypeError"], "a": 1, "run": True,
  "ex": "`x` on string. Stringi korrutamine täisarvuga kordab teksti: `\"4\" * 2` annab `\"44\"`. Selleks et saada 8, tuleks kirjutada `int(x) * y`."},
 {"q": "Mis on muutuja `a` väärtus lõpus?", "code": "a = 5\na = a + 3\na = a * 2\nprint(a)",
  "opts": ["10", "13", "16", "11"], "a": 2, "run": True,
  "ex": "Read täidetakse järjest: 5, siis 5 + 3 = 8, siis 8 * 2 = 16. Igal omistamisel kirjutatakse vana väärtus üle."},
 {"q": "Mida trükib see programm?", "code": "print(2 + 3 * 4 ** 2)",
  "opts": ["400", "50", "196", "62"], "a": 1, "run": True,
  "ex": "Kõigepealt astendamine: 4 ** 2 = 16. Siis korrutamine: 3 * 16 = 48. Lõpuks liitmine: 2 + 48 = 50."},
 {"q": "Programm arvutab ristküliku ümbermõõdu valemiga `2 * a + b` ja töötab ilma veateateta. Mis tüüpi viga see on?", "code": "",
  "opts": ["Süntaksiviga", "Täitmisaegne viga", "Loogikaviga", "Viga pole"], "a": 2,
  "ex": "Programm käivitub ja annab vastuse, aga vastus on vale, sest õige valem on `2 * (a + b)`. See on loogikaviga, mille eest Python ei hoiata."},
 {"q": "Mida trükib see programm, kui kasutaja sisestab `7`?", "code": "arv = input(\"Arv: \")\nprint(arv + 3)",
  "opts": ["10", "73", "Tekib viga: TypeError", "7 3"], "a": 2, "run": True, "inputs": ["7"],
  "ex": "`input()` tagastab stringi `\"7\"`. Stringi ja arvu liitmine ei ole lubatud, seetõttu tekib TypeError. Parandus: `int(input(...))`."},
],
"ex": [
 {"id": "m1e1", "kind": "paranda", "title": "Ristküliku pindala", "level": 1,
  "task": "Programm peab küsima ristküliku pikkuse ja laiuse (need võivad olla murdarvud) ning väljastama pindala. Koodis on **kaks viga**: üks süntaksiviga ja üks täitmisaegne viga.",
  "start": 'pikkus = input("Sisesta pikkus: ")\nlaius = input("Sisesta laius: ")\npindala = pikkus * laius\nprint("Pindala on" pindala)\n',
  "inputs": "4\n2.5",
  "tests": [{"in": ["4", "2.5"], "nums": [10]}, {"in": ["3", "3"], "nums": [9]}, {"in": ["1.5", "2"], "nums": [3]}],
  "hints": ["Mis peab olema `print()` sees kahe asja vahel?", "Mis tüüpi väärtuse `input()` tagastab? Kas stringe saab omavahel korrutada?"],
  "sol": 'pikkus = float(input("Sisesta pikkus: "))\nlaius = float(input("Sisesta laius: "))\npindala = pikkus * laius\nprint("Pindala on", pindala)\n'},
 {"id": "m1e2", "kind": "paranda", "title": "Laudlina ümbermõõt", "level": 1,
  "task": "Programm arvutab ümmarguse laudlina ümbermõõdu raadiuse järgi (valem 2πr). Programm töötab, aga annab vale vastuse. Leia **loogikaviga**.",
  "start": 'import math\nraadius = float(input("Sisesta laudlina raadius (m): "))\nymbermoot = 2 * math.pi + raadius\nprint(f"Ümbermõõt on {ymbermoot:.2f} m")\n',
  "inputs": "1",
  "tests": [{"in": ["1"], "nums": [6.28]}, {"in": ["0.5"], "nums": [3.14]}, {"in": ["0.75"], "nums": [4.71]}],
  "hints": ["Arvuta raadiusega 1 käsitsi välja: 2 · 3.14 · 1 = 6.28. Mida programm väljastab?"],
  "sol": 'import math\nraadius = float(input("Sisesta laudlina raadius (m): "))\nymbermoot = 2 * math.pi * raadius\nprint(f"Ümbermõõt on {ymbermoot:.2f} m")\n'},
 {"id": "m1e3", "kind": "paranda", "title": "Kolme hinde keskmine", "level": 1,
  "task": "Programm küsib kolm hinnet ja väljastab nende keskmise. Hinnetega 3, 4 ja 5 peaks vastus olema 4.0, kuid programm väljastab midagi muud. Miks?",
  "start": 'a = int(input("1. hinne: "))\nb = int(input("2. hinne: "))\nc = int(input("3. hinne: "))\nkeskmine = a + b + c / 3\nprint("Keskmine:", round(keskmine, 2))\n',
  "inputs": "3\n4\n5",
  "tests": [{"in": ["3", "4", "5"], "nums": [4.0]}, {"in": ["5", "5", "4"], "nums": [4.67]}, {"in": ["1", "2", "2"], "nums": [1.67]}],
  "hints": ["Tehete järjekord: kumb tehakse enne, kas `+` või `/`?"],
  "sol": 'a = int(input("1. hinne: "))\nb = int(input("2. hinne: "))\nc = int(input("3. hinne: "))\nkeskmine = (a + b + c) / 3\nprint("Keskmine:", round(keskmine, 2))\n'},
 {"id": "m1e4", "kind": "kirjuta", "title": "Bussisõit", "level": 2,
  "task": "Kasutaja sisestab bussi **väljumise** tunni ja minuti ning **saabumise** tunni ja minuti. Kõik neli väärtust sisestatakse eraldi. Sõit ei lähe üle südaöö. Väljasta sõidu kestus kujul `Sõit kestis 2 h 20 min`.\n\nNäide: 8, 15, 10, 35 annab tulemuse `2 h 20 min`.",
  "start": '# 1. Küsi neli täisarvu (int)\n\n# 2. Teisenda mõlemad kellaajad minutiteks alates südaööst\n\n# 3. Lahuta ja teisenda tagasi tundideks ja minutiteks (// ja %)\n\n# 4. Väljasta\n',
  "inputs": "8\n15\n10\n35",
  "tests": [{"in": ["8", "15", "10", "35"], "nums": [2, 20]}, {"in": ["6", "50", "7", "05"], "nums": [0, 15]}, {"in": ["13", "0", "13", "59"], "nums": [0, 59]}, {"in": ["0", "45", "23", "10"], "nums": [22, 25]}],
  "hints": ["Kell 8:15 on südaööst möödunud 8 * 60 + 15 = 495 minutit.", "Kui sõit kestis 140 minutit, siis tunnid = 140 // 60 ja minutid = 140 % 60."],
  "sol": 'v_tund = int(input("Väljumise tund: "))\nv_min = int(input("Väljumise minut: "))\ns_tund = int(input("Saabumise tund: "))\ns_min = int(input("Saabumise minut: "))\n\nvaljumine = v_tund * 60 + v_min\nsaabumine = s_tund * 60 + s_min\nkestus = saabumine - valjumine\n\nprint("Sõit kestis", kestus // 60, "h", kestus % 60, "min")\n'},
 {"id": "m1e5", "kind": "kirjuta", "title": "Põranda värvimine", "level": 1,
  "task": "Küsi ruumi pikkus ja laius meetrites ning värvikulu liitrites ruutmeetri kohta. Väljasta, mitu liitrit värvi on põranda värvimiseks vaja, **kahe kohaga pärast koma**.\n\nNäide: 5, 4, 0.1 annab tulemuse `Vaja on 2.00 liitrit värvi`.",
  "start": '# Sisend: pikkus, laius, kulu (kõik float)\n\n# Arvutus: pindala, siis liitrid\n\n# Väljund f-stringiga: {liitrid:.2f}\n',
  "inputs": "5\n4\n0.1",
  "tests": [{"in": ["5", "4", "0.1"], "nums": [2.0]}, {"in": ["3.5", "2.8", "0.12"], "nums": [1.18]}, {"in": ["10", "10", "0.25"], "nums": [25]}],
  "hints": ["Pindala = pikkus × laius ja liitrid = pindala × kulu."],
  "sol": 'pikkus = float(input("Ruumi pikkus (m): "))\nlaius = float(input("Ruumi laius (m): "))\nkulu = float(input("Värvikulu (l/m²): "))\n\npindala = pikkus * laius\nliitrid = pindala * kulu\nprint(f"Vaja on {liitrid:.2f} liitrit värvi")\n'},
]})

# ---------------------------------------------------------------- 2
MODULES.append({
"id": "m2", "nr": 2, "title": "Tingimuslause ja stringid", "prakt": "2. praktikum",
"theory": r'''
### Võrdlemine annab True või False
| Koodis | Kuidas klaviatuuril kirjutada | Tähendus | Matemaatikas |
|---|---|---|---|
| `==` | **kaks** võrdusmärki järjest | on võrdne | = |
| `!=` | hüüumärk ja võrdusmärk | ei ole võrdne | ≠ |
| `<` | väiksem-kui märk | väiksem | < |
| `>` | suurem-kui märk | suurem | > |
| `<=` | väiksem-kui märk ja võrdusmärk | väiksem või võrdne | ≤ |
| `>=` | suurem-kui märk ja võrdusmärk | suurem või võrdne | ≥ |

Märgid kirjutatakse **kõrvuti ja ilma tühikuta** ning võrdusmärk on alati **teisena**. Kirjutised `=<`, `=>`, `=!` ja `= =` annavad süntaksivea. Märke ≠, ≤ ja ≥ Python ei tunne.

```py
print(5 > 3)
print(10 == "10")   # arv ja string ei ole kunagi võrdsed!
```

### if / elif / else
Pärast tingimust tuleb **koolon** `:`. Järgmised read peavad olema **taandatud** (4 tühikut). Taandatud read moodustavad **ploki**, mis täidetakse ainult siis, kui tingimus on tõene.

```py
temp = float(input("Temperatuur: "))
if temp < 0:
    print("Külm, pane kindad kätte")
elif temp < 15:
    print("Jahe")
else:
    print("Soe")
print("See rida täidetakse alati")
```

Python kontrollib tingimusi **ülevalt alla** ja täidab **esimese** tõese haru. Ülejäänud harud jäetakse vahele. Kõiki harusid ei pea olema: `if` võib olla ka üksi.

### and, or, not
- `a and b` on tõene ainult siis, kui **mõlemad** on tõesed.
- `a or b` on tõene, kui **vähemalt üks** on tõene.
- `not a` muudab tõeväärtuse vastupidiseks.

```py
vanus = 20
if vanus >= 18 and vanus < 65:
    print("Tööealine")
if 18 <= vanus < 65:     # Pythonis saab ka nii
    print("Sama asi")
```

> Levinud viga: `if x == 1 or 3:` on **alati** tõene, sest Python loeb seda kui `(x == 1) or 3`. Õige on kirjutada `if x == 1 or x == 3:`.

### Paaris või paaritu
`arv % 2` on 0, kui arv on paaris, ja 1, kui arv on paaritu.

### Stringid: indeks ja lõige
String on märkide jada. Märkidel on **indeksid** ja loendamine algab **nullist**.

```py
ik = "39001010000"
print(ik[0])        # esimene märk: '3'
print(ik[-1])       # viimane märk
print(ik[1:3])      # indeksid 1 ja 2 (3 ei kuulu sisse): '90'
print(len(ik))      # pikkus: 11
print(int(ik[1:3]) + 1900)
```

Lõige `s[a:b]` võtab märgid alates indeksist `a` kuni indeksini `b`, kusjuures `b` ise ei kuulu tulemusse.

Kasulikud meetodid: `s.lower()`, `s.upper()`, `s.strip()` (eemaldab tühikud otstest), `s.isdigit()` (kas kõik märgid on numbrid).

### Eesti isikukood
`GYYMMDDSSSC`: **G** näitab sugu ja sajandit (1 ja 2 tähendavad 1800. aastaid, 3 ja 4 tähendavad 1900. aastaid, 5 ja 6 tähendavad 2000. aastaid; paaritu number on mees ja paaris number naine), **YYMMDD** on sünnikuupäev, **SSS** on järjekorranumber ja **C** on kontrollnumber.

> NB! `ik[0]` on **string** `"3"`, mitte arv 3. `ik[0] == 3` on alati väär. Kasuta `ik[0] == "3"` või `int(ik[0]) == 3`.
''',
"quiz": [
 {"q": "Mida trükib see programm?", "code": "x = 7\nif x > 5:\n    print(\"A\")\nelif x > 3:\n    print(\"B\")\nelse:\n    print(\"C\")",
  "opts": ["A", "A\nB", "B", "A\nB\nC"], "a": 0, "run": True,
  "ex": "Täidetakse ainult **esimene** tõene haru. Kuigi ka `x > 3` on tõene, seda enam ei kontrollita."},
 {"q": "Mida trükib see programm?", "code": "print(10 == \"10\")", "opts": ["True", "False", "Tekib viga: TypeError", "10"], "a": 1, "run": True,
  "ex": "Täisarv ja string ei ole kunagi võrdsed. Viga ei teki, tulemus on lihtsalt `False`."},
 {"q": "Mida trükib see programm?", "code": "x = 4\nprint(x > 2 and x < 4)", "opts": ["True", "False", "4", "Tekib viga: SyntaxError"], "a": 1, "run": True,
  "ex": "`x > 2` on tõene, aga `x < 4` on väär, sest 4 ei ole väiksem kui 4. `and` nõuab, et mõlemad oleksid tõesed."},
 {"q": "Mida trükib see programm?", "code": "ik = \"49512240000\"\nprint(ik[1:3], ik[-1])", "opts": ["95 0", "951 0", "9 0", "95 4"], "a": 0, "run": True,
  "ex": "`ik[1:3]` võtab indeksid 1 ja 2, seega tulemus on `\"95\"`. `ik[-1]` on viimane märk."},
 {"q": "Mis on selles koodis valesti?", "code": "x = 5\nif x = 5:\n    print(\"viis\")",
  "opts": ["Midagi pole valesti", "Võrdlemiseks peab olema `==`; see on süntaksiviga", "Puudub else", "Taane on vale"], "a": 1,
  "ex": "Üks `=` tähendab omistamist ja kaks `==` võrdlemist. Tingimuses peab olema võrdlus, muidu tekib SyntaxError."},
],
"ex": [
 {"id": "m2e1", "kind": "paranda", "title": "Paaris või paaritu", "level": 1,
  "task": "Programm peab ütlema, kas sisestatud täisarv on paaris või paaritu. Koodis on **kolm viga**, ja kui ühe parandad, tuleb järgmine välja.",
  "start": 'arv = int(input("Sisesta täisarv: "))\nif arv % 2 = 0\n    print("Arv on paaris")\nelse:\nprint("Arv on paaritu")\n',
  "inputs": "4",
  "tests": [{"in": ["4"], "has": ["paaris"], "hasnt": ["paaritu"]}, {"in": ["7"], "has": ["paaritu"]}, {"in": ["0"], "has": ["paaris"], "hasnt": ["paaritu"]}],
  "hints": ["Võrdlemiseks kasutatakse `==`.", "Mis peab olema `if` rea lõpus?", "Vaata, kas `else` all olev rida on taandatud."],
  "sol": 'arv = int(input("Sisesta täisarv: "))\nif arv % 2 == 0:\n    print("Arv on paaris")\nelse:\n    print("Arv on paaritu")\n'},
 {"id": "m2e2", "kind": "paranda", "title": "Sugu isikukoodist", "level": 2,
  "task": "Programm peab isikukoodi esimese numbri järgi ütlema, kas tegu on mehe või naisega. Programm vastab aga alati \"Naine\". Miks?",
  "start": 'ik = input("Sisesta isikukood: ")\nesimene = ik[0]\nif esimene == 1 or esimene == 3 or esimene == 5:\n    print("Mees")\nelse:\n    print("Naine")\n',
  "inputs": "39001010000",
  "tests": [{"in": ["39001010000"], "has": ["mees"], "hasnt": ["naine"]}, {"in": ["49505050000"], "has": ["naine"], "hasnt": ["mees"]}, {"in": ["50101010000"], "has": ["mees"], "hasnt": ["naine"]}],
  "hints": ["Mis tüüpi väärtus on `ik[0]`? Kas `\"3\" == 3`?"],
  "sol": 'ik = input("Sisesta isikukood: ")\nesimene = int(ik[0])\nif esimene == 1 or esimene == 3 or esimene == 5:\n    print("Mees")\nelse:\n    print("Naine")\n'},
 {"id": "m2e3", "kind": "paranda", "title": "Suurim kolmest", "level": 2,
  "task": "Programm leiab kolmest arvust suurima. Enamasti töötab see õigesti, aga mõne sisendiga mitte. Proovi sisendit 5, 5, 1. Paranda programm nii, et see töötaks alati.",
  "start": 'a = int(input("a: "))\nb = int(input("b: "))\nc = int(input("c: "))\nif a > b and a > c:\n    suurim = a\nelif b > a and b > c:\n    suurim = b\nelse:\n    suurim = c\nprint("Suurim on", suurim)\n',
  "inputs": "5\n5\n1",
  "tests": [{"in": ["1", "2", "3"], "nums": [3]}, {"in": ["9", "2", "3"], "nums": [9]}, {"in": ["5", "5", "1"], "nums": [5]}, {"in": ["2", "8", "8"], "nums": [8]}, {"in": ["4", "1", "4"], "nums": [4]}],
  "hints": ["Kui a ja b on võrdsed, siis kas `a > b` on tõene?", "Proovi `>` asemel `>=`."],
  "sol": 'a = int(input("a: "))\nb = int(input("b: "))\nc = int(input("c: "))\nif a >= b and a >= c:\n    suurim = a\nelif b >= a and b >= c:\n    suurim = b\nelse:\n    suurim = c\nprint("Suurim on", suurim)\n'},
 {"id": "m2e4", "kind": "kirjuta", "title": "Punktid hindeks", "level": 2,
  "task": "Kasutaja sisestab punktid vahemikus 0–100. Väljasta hinne kujul `Hinne: A`.\n\n| Punktid | Hinne |\n|---|---|\n| 91–100 | A |\n| 81–90 | B |\n| 71–80 | C |\n| 61–70 | D |\n| 51–60 | E |\n| 0–50 | F |",
  "start": 'punktid = int(input("Punktid: "))\n\n# if / elif / else\n',
  "inputs": "95",
  "tests": [{"in": ["95"], "has": ["hinne: a"]}, {"in": ["81"], "has": ["hinne: b"]}, {"in": ["80"], "has": ["hinne: c"]}, {"in": ["61"], "has": ["hinne: d"]}, {"in": ["51"], "has": ["hinne: e"]}, {"in": ["50"], "has": ["hinne: f"]}, {"in": ["100"], "has": ["hinne: a"]}],
  "hints": ["Kontrolli suurimast väiksemani: `if punktid >= 91:`, `elif punktid >= 81:` jne. Kuna elif-e kontrollitakse järjest, ei pea ülemist piiri kirjutama."],
  "sol": 'punktid = int(input("Punktid: "))\nif punktid >= 91:\n    hinne = "A"\nelif punktid >= 81:\n    hinne = "B"\nelif punktid >= 71:\n    hinne = "C"\nelif punktid >= 61:\n    hinne = "D"\nelif punktid >= 51:\n    hinne = "E"\nelse:\n    hinne = "F"\nprint("Hinne:", hinne)\n'},
 {"id": "m2e5", "kind": "kirjuta", "title": "Sünniaasta isikukoodist", "level": 3,
  "task": "Kasutaja sisestab isikukoodi. Väljasta sugu (`Mees` või `Naine`) ja sünniaasta kujul `Sünniaasta: 1990`.\n\nEsimene number: 1 ja 2 tähendavad 1800. aastaid, 3 ja 4 tähendavad 1900. aastaid, 5 ja 6 tähendavad 2000. aastaid. Aasta kaks viimast numbrit on `ik[1:3]`.",
  "start": 'ik = input("Isikukood: ")\n\n# 1. sugu esimese numbri järgi (paaritu = mees)\n\n# 2. sajand esimese numbri järgi\n\n# 3. aasta = sajand + int(ik[1:3])\n',
  "inputs": "39001010000",
  "tests": [{"in": ["39001010000"], "nums": [1990], "has": ["mees"], "hasnt": ["naine"]}, {"in": ["60512240000"], "nums": [2005], "has": ["naine"]}, {"in": ["48812310000"], "nums": [1988], "has": ["naine"]}, {"in": ["18001010000"], "nums": [1880], "has": ["mees"]}],
  "hints": ["Sugu: `int(ik[0]) % 2 == 1` tähendab meest.", "Sajand: kui esimene number on 1 või 2, siis 1800; kui 3 või 4, siis 1900; muidu 2000."],
  "sol": 'ik = input("Isikukood: ")\nesimene = int(ik[0])\n\nif esimene % 2 == 1:\n    print("Mees")\nelse:\n    print("Naine")\n\nif esimene == 1 or esimene == 2:\n    sajand = 1800\nelif esimene == 3 or esimene == 4:\n    sajand = 1900\nelse:\n    sajand = 2000\n\naasta = sajand + int(ik[1:3])\nprint("Sünniaasta:", aasta)\n'},
]})

# ---------------------------------------------------------------- 3
MODULES.append({
"id": "m3", "nr": 3, "title": "Tsüklid: loendamine ja summeerimine", "prakt": "3. praktikum",
"theory": r'''
### for ja range
`for` kordab plokki iga väärtusega, mille `range` annab.

```py
for i in range(5):        # 0, 1, 2, 3, 4  (5 ei kuulu sisse!)
    print("Kordus", i)
```

| Kirjutis | Annab |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(1, 6)` | 1, 2, 3, 4, 5 |
| `range(0, 10, 2)` | 0, 2, 4, 6, 8 |
| `range(5, 0, -1)` | 5, 4, 3, 2, 1 |

### while
`while` kordab plokki seni, kuni tingimus on tõene. Kasuta seda siis, kui sa **ei tea ette**, mitu korda kordus toimub.

```py
arv = 1
while arv < 100:
    arv = arv * 2
print(arv)
```

> **Lõputu tsükkel:** kui tsükli sees ei muutu miski, mis tingimust mõjutab, ei saa tsükkel kunagi otsa. Thonnys saab selle peatada Stop-nupuga, siin katkestatakse see automaatselt.

### Kolm põhimustrit (eksamil vaja!)
**Summeerimine:** alusta nullist ja liida igal kordusel juurde.
```py
summa = 0
for i in range(1, 6):
    summa = summa + i      # võib kirjutada ka: summa += i
print("Summa:", summa)
```

**Loendamine:** alusta nullist ja suurenda ühe võrra, kui tingimus on tõene.
```py
paaris = 0
for i in range(1, 11):
    if i % 2 == 0:
        paaris = paaris + 1
print("Paarisarve:", paaris)
```

**Keskmine:** keskmine on summa jagatud arvuga. Enne jagamist kontrolli, et jagaja ei ole 0!

### Sisestamine kuni stopp-väärtuseni
```py
summa = 0
kogus = 0
arv = int(input("Arv (0 lõpetab): "))
while arv != 0:
    summa += arv
    kogus += 1
    arv = int(input("Arv (0 lõpetab): "))
if kogus > 0:
    print("Keskmine:", summa / kogus)
```

`break` lõpetab tsükli kohe. Muster `while True:` koos `break`-iga on samuti levinud.

### Jälgimistabel (testiks väga kasulik!)
Paberil koodi lugedes kirjuta tabelisse iga muutuja väärtus pärast igat kordust:

```py
s = 0
for i in range(1, 4):
    s = s + i * i
print(s)
```
| i | s |
|---|---|
| (algus) | 0 |
| 1 | 1 |
| 2 | 5 |
| 3 | 14 |

### Ennik (tuple)
Ennik on nagu list, aga seda **ei saa muuta**. Ennik kirjutatakse ümarsulgudes.
```py
kaalud = (1, 2, 3, 4, 5, 6, 7, 8, 9, 1)
print(kaalud[0], kaalud[9], len(kaalud))
```
''',
"quiz": [
 {"q": "Mida trükib see programm?", "code": "for i in range(3):\n    print(i)", "opts": ["0\n1\n2", "1\n2\n3", "0\n1\n2\n3", "3"], "a": 0, "run": True,
  "ex": "`range(3)` annab väärtused 0, 1 ja 2. Lõpuväärtus 3 ei kuulu kunagi sisse."},
 {"q": "Mida trükib see programm?", "code": "s = 0\nfor i in range(1, 5):\n    s = s + i\nprint(s)", "opts": ["15", "10", "4", "6"], "a": 1, "run": True,
  "ex": "Summeeritakse arvud 1 + 2 + 3 + 4 = 10. Arv 5 ei kuulu sisse."},
 {"q": "Mida trükib see programm?", "code": "i = 10\nwhile i > 0:\n    i = i - 3\nprint(i)", "opts": ["1", "0", "-2", "7"], "a": 2, "run": True,
  "ex": "Väärtused muutuvad nii: 10, 7, 4, 1, -2. Kui i on 1, on tingimus veel tõene, seega lahutatakse veel kord. Väärtusega -2 on tingimus väär ja tsükkel lõpeb."},
 {"q": "Mitu korda trükitakse \"Tere\"?", "code": "for i in range(2, 10, 3):\n    print(\"Tere\")", "opts": ["8 korda", "3 korda", "2 korda", "4 korda"], "a": 1,
  "ex": "`range(2, 10, 3)` annab väärtused 2, 5 ja 8. Järgmine oleks 11, aga see on üle 10."},
 {"q": "Mis selle koodiga juhtub?", "code": "i = 0\nwhile i < 5:\n    print(i)", "opts": ["Trükitakse 0 kuni 4", "Trükitakse 0 lõputult", "Süntaksiviga", "Ei trükita midagi"], "a": 1,
  "ex": "`i` ei muutu kunagi ja jääb nulliks, seega on tingimus alati tõene ja tekib lõputu tsükkel. Puudu on rida `i = i + 1`."},
 {"q": "Mida trükib see programm?", "code": "k = 0\nfor t in \"banaan\":\n    if t == \"a\":\n        k += 1\nprint(k)", "opts": ["2", "3", "6", "1"], "a": 1, "run": True,
  "ex": "`for` käib läbi ka stringi, üks täht korraga. Sõnas \"banaan\" on 3 a-tähte."},
],
"ex": [
 {"id": "m3e1", "kind": "paranda", "title": "Summa 1 kuni n", "level": 1,
  "task": "Programm peab arvutama summa 1 + 2 + … + n. Kui n = 5, peaks vastus olema 15. Koodis on **kaks loogikaviga**.",
  "start": 'n = int(input("Sisesta n: "))\nsumma = 0\nfor i in range(n):\n    summa = i\nprint("Summa on", summa)\n',
  "inputs": "5",
  "tests": [{"in": ["5"], "nums": [15]}, {"in": ["10"], "nums": [55]}, {"in": ["1"], "nums": [1]}],
  "hints": ["Milliseid väärtusi annab `range(5)`? Kas seal on 5 sees?", "`summa = i` kirjutab summa üle. Mida peaks sinna kirjutama?"],
  "sol": 'n = int(input("Sisesta n: "))\nsumma = 0\nfor i in range(1, n + 1):\n    summa = summa + i\nprint("Summa on", summa)\n'},
 {"id": "m3e2", "kind": "paranda", "title": "Stardiloendus", "level": 1,
  "task": "Programm peab loendama sekundeid tagurpidi (näiteks 3, 2, 1) ja siis väljastama `Start!`. Käivita see ja vaata, mis juhtub. Seejärel paranda viga.",
  "start": 'aeg = int(input("Mitu sekundit? "))\nwhile aeg > 0:\n    print(aeg, "...")\nprint("Start!")\n',
  "inputs": "3",
  "tests": [{"in": ["3"], "nums": [3, 2, 1], "has": ["start"]}, {"in": ["1"], "nums": [1], "has": ["start"]}],
  "hints": ["Mis peab tsükli sees iga kord muutuma, et tingimus `aeg > 0` lõpuks vääraks muutuks?"],
  "sol": 'aeg = int(input("Mitu sekundit? "))\nwhile aeg > 0:\n    print(aeg, "...")\n    aeg = aeg - 1\nprint("Start!")\n'},
 {"id": "m3e3", "kind": "paranda", "title": "Korrutustabel", "level": 1,
  "task": "Programm peab väljastama sisestatud arvu korrutustabeli **1 kuni 10**, näiteks `7 x 10 = 70`. Midagi on puudu.",
  "start": 'arv = int(input("Mis arvu korrutustabel? "))\nfor i in range(1, 10):\n    print(arv, "x", i, "=", arv * i)\n',
  "inputs": "7",
  "tests": [{"in": ["7"], "has": ["7 x 1 = 7", "7 x 10 = 70"]}, {"in": ["3"], "has": ["3 x 10 = 30"]}],
  "hints": ["Kas `range(1, 10)` sisaldab arvu 10?"],
  "sol": 'arv = int(input("Mis arvu korrutustabel? "))\nfor i in range(1, 11):\n    print(arv, "x", i, "=", arv * i)\n'},
 {"id": "m3e4", "kind": "kirjuta", "title": "Hinnete keskmine", "level": 2,
  "task": "Kõigepealt küsi, mitu hinnet sisestatakse. Seejärel küsi tsükliga need hinded. Väljasta hinnete **keskmine** (2 kohta pärast koma) ja **mitu viite** oli.\n\nNäide: 4 hinnet (5, 4, 5, 3) annavad keskmiseks 4.25 ja viite on 2.",
  "start": 'kogus = int(input("Mitu hinnet? "))\nsumma = 0\nviied = 0\n\n# for-tsükkel, mis kordub kogus korda\n\n',
  "inputs": "4\n5\n4\n5\n3",
  "tests": [{"in": ["4", "5", "4", "5", "3"], "nums": [4.25, 2]}, {"in": ["3", "3", "3", "3"], "nums": [3.0, 0]}, {"in": ["2", "5", "5"], "nums": [5.0, 2]}],
  "hints": ["`for i in range(kogus):` ja tsükli sees `hinne = int(input(...))`.", "Summeeri hinded ja loenda viied: `if hinne == 5:`."],
  "sol": 'kogus = int(input("Mitu hinnet? "))\nsumma = 0\nviied = 0\nfor i in range(kogus):\n    hinne = int(input("Hinne: "))\n    summa = summa + hinne\n    if hinne == 5:\n        viied = viied + 1\nprint(f"Keskmine: {summa / kogus:.2f}")\nprint("Viisi:", viied)\n'},
 {"id": "m3e5", "kind": "kirjuta", "title": "Paaritud arvud kuni nullini", "level": 2,
  "task": "Kasutaja sisestab täisarve seni, kuni ta sisestab **0**. Väljasta, mitu **paaritut** arvu sisestati ja mis on nende summa.\n\nNäide: 3, 4, 5, 0 annavad tulemuse: paarituid on 2 ja nende summa on 8.",
  "start": 'kogus = 0\nsumma = 0\narv = int(input("Arv (0 lõpetab): "))\n\n# while arv != 0:\n\n',
  "inputs": "3\n4\n5\n0",
  "tests": [{"in": ["3", "4", "5", "0"], "nums": [2, 8]}, {"in": ["2", "4", "0"], "nums": [0, 0]}, {"in": ["-3", "7", "0"], "nums": [2, 4]}, {"in": ["0"], "nums": [0, 0]}],
  "hints": ["Ära unusta tsükli lõpus uut arvu küsida, muidu tekib lõputu tsükkel.", "Paaritu arv: `arv % 2 != 0`."],
  "sol": 'kogus = 0\nsumma = 0\narv = int(input("Arv (0 lõpetab): "))\nwhile arv != 0:\n    if arv % 2 != 0:\n        kogus = kogus + 1\n        summa = summa + arv\n    arv = int(input("Arv (0 lõpetab): "))\nprint("Paarituid arve:", kogus)\nprint("Nende summa:", summa)\n'},
 {"id": "m3e6", "kind": "kirjuta", "title": "Isikukoodi kontrollnumber", "level": 3,
  "task": "Kontrolli, kas isikukoodi viimane number (kontrollnumber) on õige. Väljasta `Kontrollnumber on õige` või `Kontrollnumber on vale`.\n\n**Algoritm:** korruta esimesed 10 numbrit **I astme kaaludega** `1 2 3 4 5 6 7 8 9 1`, liida korrutised kokku ja leia summa jääk 11-ga jagamisel. Kui jääk on alla 10, on see kontrollnumber. Kui jääk on 10, korda arvutust **II astme kaaludega** `3 4 5 6 7 8 9 1 2 3`. Kui ka siis tuleb jäägiks 10, on kontrollnumber 0.\n\nKasuta kaalude jaoks ennikuid.",
  "start": 'ik = input("Isikukood: ")\nkaalud1 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 1)\nkaalud2 = (3, 4, 5, 6, 7, 8, 9, 1, 2, 3)\n\n',
  "inputs": IK1,
  "tests": [{"in": [IK1], "has": ["õige"], "hasnt": ["vale"]}, {"in": [IK2], "has": ["õige"], "hasnt": ["vale"]}, {"in": [IK3], "has": ["õige"], "hasnt": ["vale"]}, {"in": [IK_VALE], "has": ["vale"], "hasnt": ["õige"]}],
  "hints": ["`for i in range(10):` ja `summa += int(ik[i]) * kaalud1[i]`.", "Kontrollnumber `int(ik[10])` tuleb võrrelda arvutatud jäägiga."],
  "sol": 'ik = input("Isikukood: ")\nkaalud1 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 1)\nkaalud2 = (3, 4, 5, 6, 7, 8, 9, 1, 2, 3)\n\nsumma = 0\nfor i in range(10):\n    summa = summa + int(ik[i]) * kaalud1[i]\njaak = summa % 11\n\nif jaak == 10:\n    summa = 0\n    for i in range(10):\n        summa = summa + int(ik[i]) * kaalud2[i]\n    jaak = summa % 11\n    if jaak == 10:\n        jaak = 0\n\nif jaak == int(ik[10]):\n    print("Kontrollnumber on õige")\nelse:\n    print("Kontrollnumber on vale")\n'},
]})

# ---------------------------------------------------------------- 4
MODULES.append({
"id": "m4", "nr": 4, "title": "Stringid ja listid", "prakt": "4. praktikum",
"theory": r'''
### String on järjend
```py
sona = "Haapsalu"
print(sona[0], sona[-1])   # esimene ja viimane
print(sona[2:5])           # indeksid 2, 3, 4
print(sona[::-1])          # tagurpidi
for taht in sona:
    print(taht, end=" ")
```

Stringi **ei saa muuta**: `sona[0] = "h"` annab vea. Kui vaja, tuleb teha uus string: `sona = "h" + sona[1:]`.

`split()` tükeldab stringi listiks. Failide lugemisel on see kõige olulisem meetod!
```py
lause = "Python on tore keel"
sonad = lause.split()          # tühikute kohalt
print(sonad, len(sonad))
rida = "Mari;23;Tallinn"
osad = rida.split(";")         # semikoolonite kohalt
print(osad[0], osad[1])
```

### List
List on järjestatud kogum väärtusi. Erinevalt stringist **saab listi muuta**.
```py
hinded = [5, 4, 3]
hinded.append(5)        # lisa lõppu
hinded[0] = 4           # muuda esimest elementi
print(hinded, len(hinded))
```

Tühi list on `[]`. Tavaline muster on alustada tühja listiga ja lisada sinna elemente tsükliga:
```py
ruudud = []
for i in range(1, 6):
    ruudud.append(i * i)
print(ruudud)
```

### Listi läbimine kahel viisil
```py
hinded = [5, 4, 3, 5]
for h in hinded:                 # elementide kaupa
    print(h)
for i in range(len(hinded)):     # indeksite kaupa
    print(i, hinded[i])
```
Indeksite kaupa läbimist on vaja siis, kui tahad teada elemendi **asukohta** või kasutada mitut listi korraga.

> Kui listis on `n` elementi, on indeksid vahemikus **0 kuni n−1**. Indeks `n` annab vea **IndexError**.

### Seotud listid (eksami põhiidee!)
Sama indeks tähendab sama inimest või asja:
```py
nimed = ["Mari", "Jaan", "Kati"]
vanused = [21, 34, 19]
for i in range(len(nimed)):
    print(nimed[i], "on", vanused[i], "aastane")
```

### Eksamil lubatud ja keelatud
Listidega tohib eksamil kasutada ainult `len()`, `range()` ja `.append()`. **Ei tohi** kasutada `max()`, `min()`, `sum()`, `sort()`, `sorted()`, `index()`, `count()` jne. Kõik need tuleb ise tsükliga kirjutada (sellest räägib 5. moodul). Stringi meetodid, näiteks `split()`, `strip()` ja `lower()`, on lubatud.
''',
"quiz": [
 {"q": "Mida trükib see programm?", "code": "s = \"Haapsalu\"\nprint(s[0], s[-1], s[2:5])", "opts": ["H u aps", "H u aap", "H l aps", "a u psa"], "a": 0, "run": True,
  "ex": "`s[0]` on 'H' ja `s[-1]` on 'u'. `s[2:5]` võtab indeksid 2, 3 ja 4, mis annavad tulemuseks 'aps'."},
 {"q": "Mida trükib see programm?", "code": "l = [3, 8, 1]\nl.append(5)\nprint(len(l), l[1])", "opts": ["4 8", "4 3", "3 8", "4 1"], "a": 0, "run": True,
  "ex": "Pärast `append` käsku on listis 4 elementi. `l[1]` on **teine** element, sest indeksid algavad nullist."},
 {"q": "Mida trükib see programm?", "code": "l = [10, 20, 30]\nprint(l[3])", "opts": ["30", "None", "Tekib viga: IndexError", "[]"], "a": 2, "run": True,
  "ex": "Listis on 3 elementi, seega on indeksid 0, 1 ja 2. Indeksit 3 ei ole olemas."},
 {"q": "Mida trükib see programm?", "code": "nimed = [\"Mari\", \"Jaan\", \"Kati\"]\nvanused = [21, 34, 19]\nprint(nimed[2], vanused[2])", "opts": ["Jaan 34", "Kati 19", "Kati 34", "Jaan 19"], "a": 1, "run": True,
  "ex": "Seotud listides kuuluvad sama indeksiga elemendid kokku. Indeks 2 tähendab kolmandat elementi."},
 {"q": "Mida trükib see programm?", "code": "osad = \"Tartu;12;5.5\".split(\";\")\nprint(len(osad), osad[1] + osad[1])", "opts": ["3 24", "3 1212", "2 1212", "3 11.0"], "a": 1, "run": True,
  "ex": "`split` tagastab **stringide** listi. `\"12\" + \"12\"` liidab tekstid kokku ja annab tulemuseks `\"1212\"`."},
],
"ex": [
 {"id": "m4e1", "kind": "paranda", "title": "Palindroom", "level": 2,
  "task": "Palindroom on sõna, mis on tagant ette lugedes sama, näiteks kirik või Kook. Suur- ja väiketähti ei eristata. Praegu väidab programm, et **iga** sõna on palindroom. Väljund peab olema `On palindroom` või `Ei ole palindroom`.",
  "start": 'sona = input("Sisesta sõna: ")\ntagurpidi = ""\nfor i in range(len(sona)):\n    tagurpidi = tagurpidi + sona[i]\nif sona == tagurpidi:\n    print("On palindroom")\nelse:\n    print("Ei ole palindroom")\n',
  "inputs": "kala",
  "tests": [{"in": ["kirik"], "has": ["on palindroom"], "hasnt": ["ei ole"]}, {"in": ["kala"], "has": ["ei ole palindroom"]}, {"in": ["Kook"], "has": ["on palindroom"], "hasnt": ["ei ole"]}, {"in": ["Python"], "has": ["ei ole palindroom"]}],
  "hints": ["Prindi `tagurpidi` välja ja vaata, mis seal on. Kas uus täht peaks minema stringi algusesse või lõppu?", "Suur- ja väiketähtede eiramiseks kasuta `sona = sona.lower()`."],
  "sol": 'sona = input("Sisesta sõna: ").lower()\ntagurpidi = ""\nfor i in range(len(sona)):\n    tagurpidi = sona[i] + tagurpidi\nif sona == tagurpidi:\n    print("On palindroom")\nelse:\n    print("Ei ole palindroom")\n'},
 {"id": "m4e2", "kind": "paranda", "title": "Võistluse tulemused", "level": 1,
  "task": "Programm peab seotud listide abil väljastama iga osaleja punktid. Viimase osaleja asemel tekib aga viga.",
  "start": 'nimed = ["Mari", "Jaan", "Kati", "Peeter"]\npunktid = [78, 92, 65, 88]\nfor i in range(len(nimed) + 1):\n    print(nimed[i], "-", punktid[i], "punkti")\n',
  "inputs": "",
  "tests": [{"in": [], "has": ["mari - 78 punkti", "peeter - 88 punkti"]}],
  "hints": ["Mitu elementi on listis ja milline on suurim lubatud indeks?"],
  "sol": 'nimed = ["Mari", "Jaan", "Kati", "Peeter"]\npunktid = [78, 92, 65, 88]\nfor i in range(len(nimed)):\n    print(nimed[i], "-", punktid[i], "punkti")\n'},
 {"id": "m4e3", "kind": "kirjuta", "title": "Täishäälikud", "level": 1,
  "task": "Kasutaja sisestab lause. Loenda, mitu täishäälikut (`aeiouõäöü`) selles on. Arvesta ka suurtähti.\n\nNäide: lauses `Tere hommikust` on 5 täishäälikut.",
  "start": 'lause = input("Lause: ")\ntaishaalikud = "aeiouõäöü"\nkogus = 0\n\n',
  "inputs": "Tere hommikust",
  "tests": [{"in": ["Tere hommikust"], "nums": [5]}, {"in": ["Õun ja pirn"], "nums": [4]}, {"in": ["xyz"], "nums": [0]}, {"in": ["AEIOU"], "nums": [5]}],
  "hints": ["`for taht in lause.lower():` ja `if taht in taishaalikud:`."],
  "sol": 'lause = input("Lause: ")\ntaishaalikud = "aeiouõäöü"\nkogus = 0\nfor taht in lause.lower():\n    if taht in taishaalikud:\n        kogus = kogus + 1\nprint("Täishäälikuid:", kogus)\n'},
 {"id": "m4e4", "kind": "kirjuta", "title": "Temperatuurid listi", "level": 2, "exam": True,
  "task": "Kasutaja sisestab **5 temperatuuri**. Salvesta need listi. Väljasta **keskmine** (2 kohta pärast koma) ja **mitu päeva oli keskmisest soojem**.\n\nSiin on list vajalik, sest keskmist ei tea enne, kui kõik arvud on sisestatud. Pärast seda tuleb kõik arvud uuesti läbi käia.",
  "start": 'temperatuurid = []\nfor i in range(5):\n    t = float(input("Temperatuur: "))\n    # lisa listi\n\n# summa ja keskmine\n\n# loenda keskmisest soojemad\n',
  "inputs": "2\n-1\n4\n7\n3",
  "tests": [{"in": ["2", "-1", "4", "7", "3"], "nums": [3.0, 2]}, {"in": ["10", "10", "10", "10", "10"], "nums": [10.0, 0]}, {"in": ["-5", "-3", "-8", "-1", "-2"], "nums": [-3.8, 3]}],
  "hints": ["`temperatuurid.append(t)`", "Teine tsükkel: `for t in temperatuurid: if t > keskmine: ...`"],
  "sol": 'temperatuurid = []\nfor i in range(5):\n    t = float(input("Temperatuur: "))\n    temperatuurid.append(t)\n\nsumma = 0\nfor t in temperatuurid:\n    summa = summa + t\nkeskmine = summa / len(temperatuurid)\n\nsoojemad = 0\nfor t in temperatuurid:\n    if t > keskmine:\n        soojemad = soojemad + 1\n\nprint(f"Keskmine: {keskmine:.2f}")\nprint("Keskmisest soojemaid päevi:", soojemad)\n'},
 {"id": "m4e5", "kind": "kirjuta", "title": "Pikim sõna", "level": 2, "exam": True,
  "task": "Kasutaja sisestab lause. Väljasta **sõnade arv** ja **pikim sõna**. Kui mitu sõna on sama pikad, väljasta esimene neist. `max()` kasutamine ei ole lubatud.",
  "start": 'lause = input("Lause: ")\nsonad = lause.split()\n\n',
  "inputs": "Python on tore keel",
  "tests": [{"in": ["Python on tore keel"], "nums": [4], "has": ["python"]}, {"in": ["a bb ccc dd"], "nums": [4], "has": ["ccc"]}, {"in": ["Haapsalu kolledž"], "nums": [2], "has": ["haapsalu"]}],
  "hints": ["Alusta nii: `pikim = sonad[0]`. Seejärel käi sõnad läbi ja võrdle `len(sona) > len(pikim)`."],
  "sol": 'lause = input("Lause: ")\nsonad = lause.split()\npikim = sonad[0]\nfor sona in sonad:\n    if len(sona) > len(pikim):\n        pikim = sona\nprint("Sõnu:", len(sonad))\nprint("Pikim sõna:", pikim)\n'},
]})

# ---------------------------------------------------------------- 5
MODULES.append({
"id": "m5", "nr": 5, "title": "Listide algoritmid", "prakt": "5. praktikum",
"theory": r'''
Eksamil on vaja kõiki neid mustreid ning sealjuures **ilma** funktsioonideta `max`, `min`, `sum`, `sort` ja `index`. Õpi need mustrid nii hästi selgeks, et suudad neid peast kirjutada.

```py
punktid = [78, 92, 65, 88, 71]
```

### Summa ja keskmine
```py
punktid = [78, 92, 65, 88, 71]
summa = 0
for p in punktid:
    summa = summa + p
keskmine = summa / len(punktid)
print(summa, round(keskmine, 2))
```

### Loendamine tingimusega
```py
punktid = [78, 92, 65, 88, 71]
yle_80 = 0
for p in punktid:
    if p > 80:
        yle_80 = yle_80 + 1
print("Üle 80:", yle_80)
```

### Maksimum koos indeksiga
Alusta **listi esimesest elemendist**, mitte nullist, sest kõik väärtused võivad olla negatiivsed! Kui jätad meelde **indeksi**, leiad seotud listist näiteks nime.
```py
nimed = ["Mari", "Jaan", "Kati", "Peeter", "Liis"]
punktid = [78, 92, 65, 88, 71]
suurima_koht = 0
for i in range(len(punktid)):
    if punktid[i] > punktid[suurima_koht]:
        suurima_koht = i
print("Parim:", nimed[suurima_koht], punktid[suurima_koht])
```
Miinimum leitakse samamoodi, aga märgiga `<`.

### Otsimine
Kasuta **lippu**, mis jätab meelde, kas otsitav leiti. Vastus „ei leitud" tuleb anda alles **pärast** tsüklit!
```py
nimed = ["Mari", "Jaan", "Kati", "Peeter", "Liis"]
otsitav = "Kati"
koht = -1
for i in range(len(nimed)):
    if nimed[i] == otsitav:
        koht = i
        break
if koht == -1:
    print(otsitav, "ei leitud")
else:
    print(otsitav, "on kohal", koht + 1)
```

### Uus list tingimuse järgi
```py
punktid = [78, 92, 65, 88, 71]
head = []
for p in punktid:
    if p >= 75:
        head.append(p)
print(head)
```

### Mullsortimine
Võrdle **naabreid** ja vaheta need, kui nad on vales järjekorras. Pärast igat läbimist on järjekordne suurim element õigel kohal lõpus. Kui tegemist on seotud listidega, tuleb vahetada **mõlemas** listis!
```py
nimed = ["Mari", "Jaan", "Kati"]
punktid = [78, 92, 65]
n = len(punktid)
for i in range(n - 1):
    for j in range(n - 1 - i):
        if punktid[j] > punktid[j + 1]:     # kasvavalt
            punktid[j], punktid[j + 1] = punktid[j + 1], punktid[j]
            nimed[j], nimed[j + 1] = nimed[j + 1], nimed[j]
print(nimed, punktid)
```
Kahanevas järjekorras sorteerimiseks muuda võrdlusmärk vastupidiseks (`<`).
''',
"quiz": [
 {"q": "Mida trükib see programm?", "code": "l = [4, 2, 7]\nvahim = 0\nfor x in l:\n    if x < vahim:\n        vahim = x\nprint(vahim)", "opts": ["2", "0", "4", "7"], "a": 1, "run": True,
  "ex": "Ükski listi element ei ole väiksem kui algväärtus 0, seega jääb vastuseks 0. Õige oleks alustada nii: `vahim = l[0]`."},
 {"q": "Mida trükib see programm?", "code": "l = [5, 3, 8, 3]\nkoht = -1\nfor i in range(len(l)):\n    if l[i] == 3:\n        koht = i\n        break\nprint(koht)", "opts": ["1", "3", "2", "-1"], "a": 0, "run": True,
  "ex": "Esimene 3 asub indeksil 1 ja `break` lõpetab tsükli kohe. Ilma `break`-ita oleks vastus 3, sest leitaks viimane esinemine."},
 {"q": "Mida trükib see programm?", "code": "l = [5, 3, 8, 3]\nk = 0\nfor x in l:\n    if x > 4:\n        k += 1\nprint(k)", "opts": ["2", "13", "3", "1"], "a": 0, "run": True,
  "ex": "Loendatakse elemendid, mis on suuremad kui 4. Neid on kaks: 5 ja 8."},
 {"q": "Mis on listis pärast mullsortimise **esimest** läbimist (`j` käib kõik naabripaarid läbi, kasvav järjekord)?", "code": "[5, 1, 4, 2]",
  "opts": ["[1, 2, 4, 5]", "[1, 4, 2, 5]", "[1, 5, 4, 2]", "[5, 4, 2, 1]"], "a": 1,
  "ex": "Võrdlused: 5 ja 1 vahetatakse, siis 5 ja 4 vahetatakse, siis 5 ja 2 vahetatakse. Tulemus on [1, 4, 2, 5]. Suurim element on nüüd lõpus, aga ülejäänud ei ole veel järjekorras."},
 {"q": "Miks on suurima otsimisel parem alustada nii: `suurim = l[0]` ja mitte `suurim = 0`?", "code": "",
  "opts": ["Nii on kiirem", "Kui kõik arvud on negatiivsed, jääks vastuseks vale 0", "0 ei ole lubatud algväärtus", "Vahet ei ole"], "a": 1,
  "ex": "Kui list on näiteks [-5, -2, -9], ei ole ükski element suurem kui 0, seega oleks vastus 0. Seda arvu listis ei olegi."},
],
"ex": [
 {"id": "m5e1", "kind": "paranda", "title": "Külmim päev", "level": 1, "exam": True,
  "task": "Programm peab leidma listist kõige madalama temperatuuri. Õige vastus on −9.8. Koodis on **kaks viga**.",
  "start": 'temperatuurid = [-3.5, -7.2, 1.4, -1.0, -9.8, 2.3]\nvahim = 0\nfor t in temperatuurid:\n    if t > vahim:\n        vahim = t\nprint("Külmim temperatuur:", vahim)\n',
  "inputs": "",
  "tests": [{"in": [], "nums": [-9.8]}],
  "hints": ["Mis peaks olema algväärtus? Vaata teooriast mustrit.", "Kas miinimumi otsimisel peaks võrdlusmärk olema `>` või `<`?"],
  "sol": 'temperatuurid = [-3.5, -7.2, 1.4, -1.0, -9.8, 2.3]\nvahim = temperatuurid[0]\nfor t in temperatuurid:\n    if t < vahim:\n        vahim = t\nprint("Külmim temperatuur:", vahim)\n'},
 {"id": "m5e2", "kind": "paranda", "title": "Rahvarohkeim riik", "level": 2, "exam": True,
  "task": "Programm peab väljastama riigi, kus on kõige rohkem elanikke. Õige vastus on Soome, aga programm ütleb midagi muud. Viga on ainult ühe rea **taandes**.",
  "start": 'riigid = ["Eesti", "Soome", "Leedu", "Läti"]\nelanikud = [1.37, 5.6, 2.89, 1.87]\nsuurim = elanikud[0]\nkoht = 0\nfor i in range(len(elanikud)):\n    if elanikud[i] > suurim:\n        suurim = elanikud[i]\nkoht = i\nprint("Kõige rohkem elanikke:", riigid[koht], suurim, "mln")\n',
  "inputs": "",
  "tests": [{"in": [], "has": ["soome"], "hasnt": ["läti"], "nums": [5.6]}],
  "hints": ["Rida `koht = i` täidetakse praegu alles pärast tsüklit. Millal peaks see täidetama?"],
  "sol": 'riigid = ["Eesti", "Soome", "Leedu", "Läti"]\nelanikud = [1.37, 5.6, 2.89, 1.87]\nsuurim = elanikud[0]\nkoht = 0\nfor i in range(len(elanikud)):\n    if elanikud[i] > suurim:\n        suurim = elanikud[i]\n        koht = i\nprint("Kõige rohkem elanikke:", riigid[koht], suurim, "mln")\n'},
 {"id": "m5e3", "kind": "paranda", "title": "Nime otsimine", "level": 2, "exam": True,
  "task": "Programm otsib listist nime. Kui otsid nime `Toomas`, kirjutab programm 5 korda `ei ole listis`, aga see peaks ilmuma **üks kord**. Ka siis, kui nimi leitakse, väljastatakse lisaks segadust tekitavaid ridu.",
  "start": 'nimed = ["Mari", "Jaan", "Kati", "Peeter", "Liis"]\notsitav = input("Keda otsid? ")\nfor i in range(len(nimed)):\n    if nimed[i] == otsitav:\n        print(otsitav, "on listis kohal", i + 1)\n    else:\n        print(otsitav, "ei ole listis")\n',
  "inputs": "Toomas",
  "tests": [{"in": ["Kati"], "has": ["kohal 3"], "hasnt": ["ei ole"]}, {"in": ["Toomas"], "once": ["ei ole listis"]}, {"in": ["Mari"], "has": ["kohal 1"], "hasnt": ["ei ole"]}],
  "hints": ["Vastuse „ei ole listis\" saab anda alles siis, kui kõik nimed on läbi vaadatud, ehk **pärast** tsüklit.", "Kasuta lippu: `koht = -1` enne tsüklit."],
  "sol": 'nimed = ["Mari", "Jaan", "Kati", "Peeter", "Liis"]\notsitav = input("Keda otsid? ")\nkoht = -1\nfor i in range(len(nimed)):\n    if nimed[i] == otsitav:\n        koht = i\n        break\nif koht == -1:\n    print(otsitav, "ei ole listis")\nelse:\n    print(otsitav, "on listis kohal", koht + 1)\n'},
 {"id": "m5e4", "kind": "kirjuta", "title": "Parim tulemus (seotud listid)", "level": 2, "exam": True,
  "task": "Küsi kordamööda nime ja tulemust (float), kuni nime asemel sisestatakse **tühi rida**. Salvesta nimed ja tulemused seotud listidesse. Väljasta:\n- osalejate arv\n- **parim** (suurim) tulemus koos nimega\n- keskmine tulemus (2 kohta pärast koma)\n- mitu osalejat oli keskmisest parem",
  "start": 'nimed = []\ntulemused = []\nwhile True:\n    nimi = input("Nimi (tühi rida lõpetab): ")\n    if nimi == "":\n        break\n    # küsi tulemus ja lisa mõlemasse listi\n\n',
  "inputs": "Mari\n12.5\nJaan\n14.1\nKati\n11.0\n",
  "tests": [{"in": ["Mari", "12.5", "Jaan", "14.1", "Kati", "11.0", ""], "nums": [3, 14.1, 12.53, 1], "has": ["jaan"]}, {"in": ["A", "5", "B", "7", "C", "9", "D", "3", ""], "nums": [4, 9, 6.0, 2], "has": ["c"]}],
  "hints": ["Parima jaoks: `parim = 0` (see on indeks) ja `if tulemused[i] > tulemused[parim]: parim = i`.", "Keskmisest paremate loendamiseks on vaja juba arvutatud keskmist, seega tee seda eraldi tsüklis."],
  "sol": 'nimed = []\ntulemused = []\nwhile True:\n    nimi = input("Nimi (tühi rida lõpetab): ")\n    if nimi == "":\n        break\n    tulemus = float(input("Tulemus: "))\n    nimed.append(nimi)\n    tulemused.append(tulemus)\n\nparim = 0\nsumma = 0\nfor i in range(len(tulemused)):\n    summa = summa + tulemused[i]\n    if tulemused[i] > tulemused[parim]:\n        parim = i\nkeskmine = summa / len(tulemused)\n\nparemaid = 0\nfor t in tulemused:\n    if t > keskmine:\n        paremaid = paremaid + 1\n\nprint("Osalejaid:", len(nimed))\nprint("Parim:", nimed[parim], tulemused[parim])\nprint(f"Keskmine: {keskmine:.2f}")\nprint("Keskmisest paremaid:", paremaid)\n'},
 {"id": "m5e5", "kind": "kirjuta", "title": "Edetabel mullsortimisega", "level": 3, "exam": True,
  "task": "Sorteeri osalejad punktide järgi **kahanevalt** nii, et nimed liiguksid kaasa. Väljasta edetabel kujul `1. Jaan 92`. Funktsioone `sort()` ja `sorted()` kasutada ei tohi.",
  "start": 'nimed = ["Mari", "Jaan", "Kati", "Peeter"]\npunktid = [78, 92, 65, 88]\n\n# mullsortimine: vaheta mõlemas listis!\n\n# väljasta edetabel\n',
  "inputs": "",
  "tests": [{"in": [], "has": ["1. jaan 92", "2. peeter 88", "3. mari 78", "4. kati 65"]}],
  "hints": ["Kahanevas järjekorras sorteerimiseks vaheta naabrid siis, kui `punktid[j] < punktid[j + 1]`.", "Väljastamisel: `print(f\"{i + 1}. {nimed[i]} {punktid[i]}\")`"],
  "sol": 'nimed = ["Mari", "Jaan", "Kati", "Peeter"]\npunktid = [78, 92, 65, 88]\n\nn = len(punktid)\nfor i in range(n - 1):\n    for j in range(n - 1 - i):\n        if punktid[j] < punktid[j + 1]:\n            punktid[j], punktid[j + 1] = punktid[j + 1], punktid[j]\n            nimed[j], nimed[j + 1] = nimed[j + 1], nimed[j]\n\nfor i in range(n):\n    print(f"{i + 1}. {nimed[i]} {punktid[i]}")\n'},
]})

# ---------------------------------------------------------------- 6
MODULES.append({
"id": "m6", "nr": 6, "title": "Tekstifailid", "prakt": "6. praktikum",
"theory": r'''
Eksamil loetakse andmed **tekstifailist**, kus igal real on sama struktuur, näiteks:
```out
Mari;N;28;39.8
Kalle;M;34;42.5
```
> Selles keskkonnas on ülesande failid näha koodi all olevates **Fail:** kastides. Neid saab muuta ja nii oma programmi teiste andmetega katsetada.

### Faili lugemise põhimuster
```py
fail = open("andmed.txt", encoding="UTF-8")
nimed = []
vanused = []
for rida in fail:
    osad = rida.strip().split(";")   # "Mari;28\n" -> ["Mari", "28"]
    nimed.append(osad[0])
    vanused.append(int(osad[1]))
fail.close()
print(nimed, vanused)
```

Mida iga samm teeb:
- `open(...)` avab faili. Pane alati `encoding="UTF-8"`, muidu võivad täpitähed (õ, ä, ö, ü) valesti tulla.
- `for rida in fail` loeb faili ühe rea kaupa. Iga rida on **string**, mille lõpus on reavahetus `\n`.
- `strip()` eemaldab rea lõpust reavahetuse ja tühikud.
- `split(";")` tükeldab rea listiks.
- Iga osa on **string**, seega tuleb arvud teisendada: `int()` või `float()`.
- `close()` sulgeb faili.

> Eksamireegel: **faili tohib lugeda ainult üks kord.** Loe kõik andmed lugemise ajal listidesse ja tee arvutused hiljem listidega.

### Päiserida ja tühjad read
```py
fail = open("andmed.txt", encoding="UTF-8")
fail.readline()                  # loe esimene rida (päis) ja jäta vahele
for rida in fail:
    rida = rida.strip()
    if rida == "":               # tühi rida jäetakse vahele
        continue
    osad = rida.split(";")
    print(osad)
fail.close()
```

### Faili kirjutamine
`"w"` loob uue faili. **Kui fail on juba olemas, kirjutatakse see üle!** Kui tahad olemasolevale failile lõppu lisada, kasuta `"a"`. `write()` ei lisa ise reavahetust, seega tuleb `"\n"` ise juurde kirjutada.
```py
fail = open("tulemus.txt", "w", encoding="UTF-8")
fail.write("Mari;5\n")
fail.write("Jaan;4\n")
fail.close()
```

### with-kuju
`with` sulgeb faili automaatselt. Mõlemad kujud on õiged.
```py
with open("tulemus.txt", "w", encoding="UTF-8") as f:
    f.write("Tere\n")
```

### Levinud vead
- **FileNotFoundError**: faili nimi on vale või fail on vales kaustas. Thonnys peab fail olema programmiga samas kaustas.
- **ValueError**: `int("Nimi")` ebaõnnestub, sest päiserida jäi vahele jätmata.
- **IndexError**: `osad[1]` ebaõnnestub tühja rea korral või siis, kui `split()` sees on vale eraldaja.
''',
"quiz": [
 {"q": "Mida trükib see programm?", "code": "rida = \"Mari;23;Tallinn\\n\"\nosad = rida.strip().split(\";\")\nprint(osad[1])", "opts": ["Mari", "23", "Tallinn", "Tekib viga: IndexError"], "a": 1, "run": True,
  "ex": "`split` annab listi `[\"Mari\", \"23\", \"Tallinn\"]`. Indeks 1 on teine element."},
 {"q": "Mis tüüpi on `osad[1]` eelmises näites?", "code": "", "opts": ["int", "float", "str", "list"], "a": 2,
  "ex": "Kõik, mis tuleb `split()` tulemusest, on string. Arvutamiseks tuleb kasutada `int(osad[1])`."},
 {"q": "Mis juhtub, kui avad olemasoleva faili režiimis `\"w\"`?", "code": "", "opts": ["Uus tekst lisatakse lõppu", "Vana sisu kustutatakse ja fail kirjutatakse üle", "Tekib viga", "Faili saab ainult lugeda"], "a": 1,
  "ex": "`\"w\"` (write) alustab tühja failiga. Lõppu lisamiseks kasutatakse `\"a\"` (append)."},
 {"q": "Mida trükib see programm?", "code": "rida = \"Kati;5\\n\"\nosad = rida.split(\";\")\nprint(osad[1] == \"5\")", "opts": ["True", "False", "5", "Tekib viga: ValueError"], "a": 1, "run": True,
  "ex": "`strip()` jäi kasutamata, seega on `osad[1]` tegelikult `\"5\\n\"` ja see ei võrdu stringiga `\"5\"`. `int(\"5\\n\")` töötaks küll, aga stringide võrdlemine ei tööta."},
],
"ex": [
 {"id": "m6e1", "kind": "paranda", "title": "Tulemuste summa failist", "level": 1, "exam": True,
  "task": "Programm peab lugema failist `tulemused.txt` iga rea tulemuse ja väljastama nende summa. Koodis on **kolm viga**.",
  "files": {"tulemused.txt": "Mari;12.5\nJaan;14.1\nKati;11.0\n"},
  "start": 'fail = open("tulemus.txt", encoding="UTF-8")\nsumma = 0\nfor rida in fail:\n    osad = rida.split(",")\n    summa = summa + osad[1]\nfail.close()\nprint("Kokku:", summa)\n',
  "tests": [{"nums": [37.6]}, {"files": {"tulemused.txt": "A;1\nB;2\nC;3.5\n"}, "nums": [6.5]}],
  "hints": ["Võrdle failinime koodis ja failikasti pealkirjas.", "Mis märk eraldab failis välju?", "`osad[1]` on string. Mida on vaja, et seda liita?"],
  "sol": 'fail = open("tulemused.txt", encoding="UTF-8")\nsumma = 0\nfor rida in fail:\n    osad = rida.strip().split(";")\n    summa = summa + float(osad[1])\nfail.close()\nprint("Kokku:", round(summa, 2))\n'},
 {"id": "m6e2", "kind": "paranda", "title": "Päis ja tühi rida", "level": 2, "exam": True,
  "task": "Programm arvutab failist keskmise temperatuuri. Faili esimene rida on **päis** ja failis on ka **tühi rida**. Mõlemad ajavad programmi segadusse.",
  "files": {"ilm.txt": "kuupäev;temperatuur\n01.12;-2.5\n02.12;-4.0\n\n03.12;1.5\n"},
  "start": 'fail = open("ilm.txt", encoding="UTF-8")\ntemperatuurid = []\nfor rida in fail:\n    osad = rida.strip().split(";")\n    temperatuurid.append(float(osad[1]))\nfail.close()\n\nsumma = 0\nfor t in temperatuurid:\n    summa = summa + t\nprint(f"Keskmine temperatuur: {summa / len(temperatuurid):.2f}")\n',
  "tests": [{"nums": [-1.67]}, {"files": {"ilm.txt": "kuupäev;temperatuur\n1;10\n\n2;20\n\n"}, "nums": [15.0]}],
  "hints": ["Päise jätad vahele, kui kirjutad enne tsüklit `fail.readline()`.", "Tühja rea jätad vahele nii: `if rida.strip() == \"\": continue`."],
  "sol": 'fail = open("ilm.txt", encoding="UTF-8")\nfail.readline()\ntemperatuurid = []\nfor rida in fail:\n    rida = rida.strip()\n    if rida == "":\n        continue\n    osad = rida.split(";")\n    temperatuurid.append(float(osad[1]))\nfail.close()\n\nsumma = 0\nfor t in temperatuurid:\n    summa = summa + t\nprint(f"Keskmine temperatuur: {summa / len(temperatuurid):.2f}")\n'},
 {"id": "m6e3", "kind": "kirjuta", "title": "Keskmised skoorid", "level": 2, "exam": True,
  "task": "Failis `skoorid.txt` on igal real mängija nimi ja tema skoorid, kõik eraldatud semikooloniga. **Skooride arv võib real olla erinev.** Väljasta iga mängija keskmine skoor kujul `Mari: 8.33` ja lõpuks parim mängija kujul `Parim: Jaan (9.33)`.",
  "files": {"skoorid.txt": "Mari;7;9;9\nJaan;10;9;9\nKati;6;8;7\n"},
  "start": 'fail = open("skoorid.txt", encoding="UTF-8")\nnimed = []\nkeskmised = []\nfor rida in fail:\n    osad = rida.strip().split(";")\n    # osad[0] on nimi, osad[1:] on skoorid\n\nfail.close()\n',
  "tests": [{"nums": [8.33, 9.33, 7.0, 9.33], "has": ["parim: jaan"]}, {"files": {"skoorid.txt": "Anu;1;2;3;4\nBoris;5;5\nCarmen;2\n"}, "nums": [2.5, 5.0, 2.0, 5.0], "has": ["parim: boris"]}],
  "hints": ["Skoorid summeeri nii: `for s in osad[1:]:` ja `summa += float(s)`. Jagaja on `len(osad) - 1`.", "Parima jaoks jäta meelde indeks, nagu 5. moodulis."],
  "sol": 'fail = open("skoorid.txt", encoding="UTF-8")\nnimed = []\nkeskmised = []\nfor rida in fail:\n    osad = rida.strip().split(";")\n    summa = 0\n    for s in osad[1:]:\n        summa = summa + float(s)\n    nimed.append(osad[0])\n    keskmised.append(summa / (len(osad) - 1))\nfail.close()\n\nparim = 0\nfor i in range(len(nimed)):\n    print(f"{nimed[i]}: {keskmised[i]:.2f}")\n    if keskmised[i] > keskmised[parim]:\n        parim = i\nprint(f"Parim: {nimed[parim]} ({keskmised[parim]:.2f})")\n'},
 {"id": "m6e4", "kind": "kirjuta", "title": "Suuruselt kolmas pikkus", "level": 3, "exam": True,
  "task": "Failis `pikkused.txt` on igal real üks pikkus sentimeetrites. Leia **suuruselt kolmas** pikkus, kusjuures ka korduvad väärtused lähevad arvesse. Näiteks 190, 182, 178 tähendab, et kolmas on 178. Funktsioone `sort()` ja `max()` kasutada ei tohi.",
  "files": {"pikkused.txt": "170\n182\n165\n190\n178\n"},
  "start": 'fail = open("pikkused.txt", encoding="UTF-8")\npikkused = []\n\n',
  "tests": [{"nums": [178]}, {"files": {"pikkused.txt": "160\n160\n155\n170\n"}, "nums": [160]}, {"files": {"pikkused.txt": "150\n151\n152\n"}, "nums": [150]}],
  "hints": ["Kõige lihtsam viis: sorteeri list mullsortimisega kahanevalt ja võta `pikkused[2]`.", "Teine võimalus: hoia meeles kolme suurimat väärtust (esimene, teine ja kolmas) ning nihuta neid tsükli sees."],
  "sol": 'fail = open("pikkused.txt", encoding="UTF-8")\npikkused = []\nfor rida in fail:\n    pikkused.append(int(rida.strip()))\nfail.close()\n\nn = len(pikkused)\nfor i in range(n - 1):\n    for j in range(n - 1 - i):\n        if pikkused[j] < pikkused[j + 1]:\n            pikkused[j], pikkused[j + 1] = pikkused[j + 1], pikkused[j]\n\nprint("Suuruselt kolmas pikkus:", pikkused[2], "cm")\n'},
 {"id": "m6e5", "kind": "kirjuta", "title": "Head hinded uude faili", "level": 2, "exam": True,
  "task": "Loe failist `hinded.txt` read kujul `Nimi;hinne`. Kirjuta faili `head.txt` nende õpilaste nimed (igaüks eraldi reale), kelle hinne on **4 või 5**. Väljasta ka, mitu nime faili kirjutati.\n\nPärast käivitamist ilmub tekkinud fail väljundi alla.",
  "files": {"hinded.txt": "Mari;5\nJaan;3\nKati;4\nPeeter;2\nLiis;5\n"},
  "start": 'sisse = open("hinded.txt", encoding="UTF-8")\nvalja = open("head.txt", "w", encoding="UTF-8")\n\n',
  "tests": [{"nums": [3], "fileHas": {"head.txt": ["mari", "kati", "liis"]}, "fileHasnt": {"head.txt": ["jaan", "peeter"]}}, {"files": {"hinded.txt": "Anu;1\nBoris;4\n"}, "nums": [1], "fileHas": {"head.txt": ["boris"]}, "fileHasnt": {"head.txt": ["anu"]}}],
  "hints": ["`valja.write(osad[0] + \"\\n\")`", "Ära unusta mõlemat faili sulgeda."],
  "sol": 'sisse = open("hinded.txt", encoding="UTF-8")\nvalja = open("head.txt", "w", encoding="UTF-8")\nkogus = 0\nfor rida in sisse:\n    osad = rida.strip().split(";")\n    if int(osad[1]) >= 4:\n        valja.write(osad[0] + "\\n")\n        kogus = kogus + 1\nsisse.close()\nvalja.close()\nprint("Faili kirjutati", kogus, "nime")\n'},
]})

# ---------------------------------------------------------------- 7
MODULES.append({
"id": "m7", "nr": 7, "title": "Funktsioonid", "prakt": "7. praktikum",
"theory": r'''
### Miks funktsioonid?
Funktsioon on **nimega koodijupp**, mida saab mitu korda välja kutsuda. Funktsioonid aitavad vältida koodi kordamist ja teevad programmi paremini loetavaks.

```py
def tervita(nimi):          # nimi on PARAMEETER
    print("Tere,", nimi)

tervita("Mari")             # "Mari" on ARGUMENT
tervita("Jaan")
```

Funktsiooni **definitsioon** (`def`) üksi ei tee veel midagi. Kood käivitub alles siis, kui funktsioon **välja kutsutakse**.

### return ja print
`return` **tagastab** väärtuse sinna, kust funktsioon välja kutsuti, ja lõpetab funktsiooni töö. `print` ainult näitab väärtust ekraanil. Kui funktsioonis ei ole `return` lauset, tagastab see väärtuse `None`.

```py
def ruut(x):
    return x * x

tulemus = ruut(3) + ruut(4)
print(tulemus)
```

### Funktsioon listiga (eksamil kasulik)
```py
def keskmine(arvud):
    summa = 0
    for a in arvud:
        summa = summa + a
    return summa / len(arvud)

def suurima_indeks(arvud):
    koht = 0
    for i in range(len(arvud)):
        if arvud[i] > arvud[koht]:
            koht = i
    return koht

punktid = [78, 92, 65, 88]
nimed = ["Mari", "Jaan", "Kati", "Peeter"]
print(f"Keskmine: {keskmine(punktid):.2f}")
print("Parim:", nimed[suurima_indeks(punktid)])
```

> Eksami nõue: kui kirjutad oma funktsioonid, siis kasuta neid **kõigi** näitajate leidmiseks, mitte ainult ühe puhul.

### Lokaalsed muutujad
Funktsiooni sees loodud muutujad on **lokaalsed**: neid on olemas ainult funktsiooni sees. Väljaspool funktsiooni neid ei ole. Kui tahad funktsioonist väärtust kätte saada, kasuta `return` lauset.

### Vaikeväärtus ja mitu tagastusväärtust
```py
def tervitus(nimi, keel="et"):
    if keel == "et":
        return "Tere, " + nimi
    return "Hello, " + nimi

def min_ja_max(arvud):
    vahim = arvud[0]
    suurim = arvud[0]
    for a in arvud:
        if a < vahim:
            vahim = a
        if a > suurim:
            suurim = a
    return vahim, suurim         # tagastatakse ennik

print(tervitus("Mari"), tervitus("Mary", "en"))
v, s = min_ja_max([4, -2, 9, 1])
print(v, s)
```
''',
"quiz": [
 {"q": "Mida trükib see programm?", "code": "def f(x):\n    return x * 2\nprint(f(3) + 1)", "opts": ["7", "8", "6", "Tekib viga: TypeError"], "a": 0, "run": True,
  "ex": "`f(3)` tagastab väärtuse 6 ja sellele liidetakse 1."},
 {"q": "Mida trükib see programm?", "code": "def g(x):\n    print(x * 2)\ny = g(3)\nprint(y)", "opts": ["6\n6", "6\nNone", "None", "Tekib viga: NameError"], "a": 1, "run": True,
  "ex": "`g` trükib väärtuse 6, aga ei tagasta midagi, seega `y` väärtus on `None`."},
 {"q": "Mida trükib see programm?", "code": "def h():\n    a = 5\nh()\nprint(a)", "opts": ["5", "None", "Tekib viga: NameError", "0"], "a": 2, "run": True,
  "ex": "`a` on funktsiooni sees lokaalne muutuja. Väljaspool funktsiooni seda ei ole."},
 {"q": "Mida trükib see programm?", "code": "def ruut(n=2):\n    return n * n\nprint(ruut(), ruut(5))", "opts": ["4 25", "None 25", "Tekib viga: TypeError", "2 5"], "a": 0, "run": True,
  "ex": "Kui argumenti ei anta, kasutatakse vaikeväärtust 2."},
 {"q": "Mitu korda trükitakse \"A\"?", "code": "def f():\n    print(\"A\")\n    return\n    print(\"A\")\nf()\nf()", "opts": ["4", "2", "1", "0"], "a": 1,
  "ex": "`return` lõpetab funktsiooni kohe, seega teine `print` ei käivitu kunagi. Funktsioon kutsutakse välja kaks korda."},
],
"ex": [
 {"id": "m7e1", "kind": "paranda", "title": "print või return", "level": 1,
  "task": "Programm peab liitma kahe ringi pindalad ja väljastama summa. Programm aga jookseb kokku. Miks?",
  "start": 'import math\n\ndef ringi_pindala(r):\n    pindala = math.pi * r ** 2\n    print(pindala)\n\nkogu = ringi_pindala(2) + ringi_pindala(3)\nprint(f"Kokku: {kogu:.2f}")\n',
  "inputs": "",
  "tests": [{"in": [], "nums": [40.84]}],
  "hints": ["Mida funktsioon tagastab, kui selles ei ole `return` lauset?"],
  "sol": 'import math\n\ndef ringi_pindala(r):\n    pindala = math.pi * r ** 2\n    return pindala\n\nkogu = ringi_pindala(2) + ringi_pindala(3)\nprint(f"Kokku: {kogu:.2f}")\n'},
 {"id": "m7e2", "kind": "paranda", "title": "Algarvu kontroll", "level": 2,
  "task": "Funktsioon `on_algarv(n)` peab tagastama `True`, kui n on algarv. Kontrollkood väljastab arvud vahemikus 1 kuni 29, mis on algarvud. Õige vastus on `2 3 5 7 11 13 17 19 23 29`.",
  "start": 'def on_algarv(n):\n    if n < 2:\n        return False\n    for i in range(2, n):\n        if n % i == 0:\n            return False\n        else:\n            return True\n\n# kontroll\nfor n in range(1, 30):\n    if on_algarv(n):\n        print(n, end=" ")\n',
  "inputs": "",
  "tests": [{"in": [], "has": ["2 3 5 7 11 13 17 19 23 29"]}],
  "hints": ["Kas saad juba **esimese** jagaja kontrollimise järel öelda, et arv on algarv?", "`return True` peab olema tsüklist väljas, kui ükski jagaja ei sobinud."],
  "sol": 'def on_algarv(n):\n    if n < 2:\n        return False\n    for i in range(2, n):\n        if n % i == 0:\n            return False\n    return True\n\n# kontroll\nfor n in range(1, 30):\n    if on_algarv(n):\n        print(n, end=" ")\n'},
 {"id": "m7e3", "kind": "kirjuta", "title": "Funktsioon on_palindroom", "level": 2,
  "task": "Kirjuta funktsioon `on_palindroom(sona)`, mis **tagastab** `True` või `False` ega trüki ise midagi. Suur- ja väiketähti ei eristata. Kontrollimisel kutsub testija sinu funktsiooni välja.",
  "start": 'def on_palindroom(sona):\n    # tagasta True või False\n    pass\n\n\nprint(on_palindroom("kirik"))\nprint(on_palindroom("kala"))\n',
  "inputs": "",
  "tests": [{"in": [], "lisa": 'print("TEST:", on_palindroom("kirik"), on_palindroom("Kala"), on_palindroom("Kook"), on_palindroom("ab"))', "has": ["test: true false true false"]}],
  "hints": ["`sona = sona.lower()` ja seejärel kas tagurpidi stringi ehitamine või võrdlus `sona == sona[::-1]`."],
  "sol": 'def on_palindroom(sona):\n    sona = sona.lower()\n    tagurpidi = ""\n    for taht in sona:\n        tagurpidi = taht + tagurpidi\n    return sona == tagurpidi\n\n\nprint(on_palindroom("kirik"))\nprint(on_palindroom("kala"))\n'},
 {"id": "m7e4", "kind": "kirjuta", "title": "Listifunktsioonid", "level": 3, "exam": True,
  "task": "Kirjuta kolm funktsiooni, mis ei kasuta `sum`, `max` ega `min` funktsioone:\n- `keskmine(arvud)` tagastab keskmise,\n- `vahima_indeks(arvud)` tagastab väikseima elemendi **indeksi**,\n- `loenda_suuremaid(arvud, piir)` tagastab, mitu elementi on piirist suuremad.\n\nTestija kutsub sinu funktsioonid välja.",
  "start": 'def keskmine(arvud):\n    pass\n\ndef vahima_indeks(arvud):\n    pass\n\ndef loenda_suuremaid(arvud, piir):\n    pass\n\n\nl = [4, -2, 9, 1]\nprint(keskmine(l), vahima_indeks(l), loenda_suuremaid(l, 0))\n',
  "inputs": "",
  "tests": [{"in": [], "lisa": 'l = [5, 3, 8, 2, 7]\nprint("TEST1", keskmine(l), vahima_indeks(l), loenda_suuremaid(l, 4))', "has": ["test1 5.0 3 3"]}, {"in": [], "lisa": 'l = [-1, -7, -3]\nprint("TEST2", round(keskmine(l), 2), vahima_indeks(l), loenda_suuremaid(l, -5))', "has": ["test2 -3.67 1 2"]}],
  "hints": ["Iga funktsioon peab lõppema `return ...` lausega.", "Kopeeri mustrid 5. moodulist ja pane need funktsiooni sisse."],
  "sol": 'def keskmine(arvud):\n    summa = 0\n    for a in arvud:\n        summa = summa + a\n    return summa / len(arvud)\n\ndef vahima_indeks(arvud):\n    koht = 0\n    for i in range(len(arvud)):\n        if arvud[i] < arvud[koht]:\n            koht = i\n    return koht\n\ndef loenda_suuremaid(arvud, piir):\n    kogus = 0\n    for a in arvud:\n        if a > piir:\n            kogus = kogus + 1\n    return kogus\n\n\nl = [4, -2, 9, 1]\nprint(keskmine(l), vahima_indeks(l), loenda_suuremaid(l, 0))\n'},
]})

# ---------------------------------------------------------------- 8
MODULES.append({
"id": "m8", "nr": 8, "title": "Test ja eksam", "prakt": "8. praktikum + eksam",
"theory": r'''
### Test (17.12)
Test tehakse paberil ja arvutit ei kasutata. Testis tuleb selgitada **mõisteid**, **lugeda koodi** („mida see trükib?") ja **leida vigu**. Selleks on kõige parem harjutus teiste moodulite „Kontrolli ennast" küsimused ja jälgimistabelid. Lahenda need kõigepealt peas ja vaata alles siis vastust.

| Mõiste | Lühidalt |
|---|---|
| algoritm | täpne sammude jada ülesande lahendamiseks |
| programm | algoritm, mis on kirja pandud programmeerimiskeeles |
| interpretaator / kompilaator | interpretaator täidab koodi rida-realt (Python); kompilaator tõlgib kogu koodi enne käivitamist masinkoodiks |
| muutuja | nimega mälukoht, kus hoitakse väärtust |
| omistamine | muutujale väärtuse andmine, `x = 5` |
| andmetüüp | int, float, str, bool, list, tuple |
| avaldis | väärtuste ja tehete kombinatsioon, mis annab tulemuse |
| tingimuslause | `if` / `elif` / `else` valib haru tõeväärtuse järgi |
| tsükkel | korduvalt täidetav plokk (`for`, `while`) |
| järjend | string, list või ennik; elementidel on indeksid alates nullist |
| funktsioon / parameeter / argument | nimega koodiplokk / funktsiooni sisend definitsioonis / tegelik väärtus väljakutsel |
| süntaksiviga | kood ei vasta keele reeglitele ja programm ei käivitu |
| täitmisaegne viga (erind) | viga, mis tekib programmi töö ajal, näiteks ZeroDivisionError |
| loogikaviga | programm töötab, aga tulemus on vale |

### Eksam (14.01)
Eksam on praktiline ja seal on etteantud ülesanne. Nõuded on järgmised:
- Loe andmed **lihtsast tekstifailist** (igal real sama struktuur) **ühe korra** ja salvesta need **seotud listidesse**.
- Programm peab töötama ka **teiste testfailidega**, kus on teistsugune ridade arv ja teised andmed.
- Kasuta algoritme: summa, loendamine, keskmine, max, min, otsimine.
- Listidega on lubatud **ainult** `len()`, `range()` ja `append()`.
- Väljund peab olema korralik: ära prindi tervet listi korraga ja ümarda murdarvud.
- Muutujate nimed peavad olema selged. Kommenteeri ainult kõige olulisemaid kohti.
- **Süntaksiviga või programmi peatav viga annab 0 punkti!** Seega peab programm igal juhul käivituma, isegi kui see on pooleli.
- Lubatud on kursuse materjalid ja oma varasemad programmid, kuid **internet ei ole lubatud** (v.a kursuse leht).

### Eksamiprogrammi skelett
```py
# 1. LUGEMINE: üks kord, seotud listidesse
nimed = []
ajad = []
fail = open("andmed.txt", encoding="UTF-8")
for rida in fail:
    osad = rida.strip().split(";")
    nimed.append(osad[0])
    ajad.append(float(osad[1]))
fail.close()

# 2. ARVUTUSED: iga näitaja oma mustriga
# summa, keskmine, max/min koos indeksiga, loendamine, otsimine

# 3. VÄLJUND: korralikult ja ümardatult
print("Osalejaid:", len(nimed))
```

> Taktika: kirjuta kõigepealt lugemine ja kontrolli, et see töötab. Seejärel lisa ükshaaval iga näitaja ja **käivita programm pärast iga lisamist**. Nii on sul kogu aeg töötav programm.
''',
"quiz": [
 {"q": "Mida trükib see programm?", "code": "a = [3, 1, 2]\nb = 0\nfor i in range(len(a)):\n    b = b + a[i] * i\nprint(b)", "opts": ["6", "5", "3", "0"], "a": 1, "run": True,
  "ex": "Arvutus: 3·0 + 1·1 + 2·2 = 0 + 1 + 4 = 5. Kui teed jälgimistabeli, kirjuta igaks korduseks üles i, a[i] ja b."},
 {"q": "Mida trükib see programm?", "code": "s = \"programm\"\nk = 0\nfor i in range(len(s) - 1):\n    if s[i] == s[i + 1]:\n        k += 1\nprint(k)", "opts": ["0", "1", "2", "8"], "a": 1, "run": True,
  "ex": "Kõrvuti olevaid samu tähti on sõnas üks paar: „mm\". `range(len(s) - 1)` hoiab ära IndexErrori, mis tekiks `s[i + 1]` kasutamisel viimase tähe juures."},
 {"q": "Mida trükib see programm?", "code": "x = 15\nif x % 3 == 0:\n    print(\"Fizz\")\nif x % 5 == 0:\n    print(\"Buzz\")\nelse:\n    print(x)", "opts": ["Fizz", "Fizz\nBuzz", "Buzz", "Fizz\n15"], "a": 1, "run": True,
  "ex": "Siin on **kaks eraldi** `if` lauset, mitte `if` ja `elif`, seega kontrollitakse mõlemat. 15 jagub nii 3-ga kui ka 5-ga."},
 {"q": "Mida trükib see programm?", "code": "l = [2, 4, 6]\nfor x in l:\n    x = x * 10\nprint(l)", "opts": ["[20, 40, 60]", "[2, 4, 6]", "[2, 4, 60]", "Tekib viga: TypeError"], "a": 1, "run": True,
  "ex": "`x` on iga kord lihtsalt elemendi väärtuse koopia. Selle muutmine ei muuda listi. Listi muutmiseks tuleb kirjutada `l[i] = l[i] * 10`."},
 {"q": "Mitu viga on selles koodis?", "code": "nimed = [\"Mari\", \"Jaan\"]\nfor i in range(len(nimed))\n    print(nimed[i + 1])", "opts": ["0", "1", "2", "3"], "a": 2,
  "ex": "Esiteks puudub koolon `for` rea lõpus (süntaksiviga). Teiseks `nimed[i + 1]` annab viimasel kordusel IndexErrori."},
 {"q": "Mida trükib see programm?", "code": "def f(a, b):\n    if a > b:\n        return a - b\n    return b - a\nprint(f(3, 8), f(8, 3))", "opts": ["5 5", "-5 5", "5 -5", "None 5"], "a": 0, "run": True,
  "ex": "Funktsioon tagastab alati vahe absoluutväärtuse, sest suuremast arvust lahutatakse väiksem."},
],
"ex": [
 {"id": "m8e1", "kind": "paranda", "title": "Eksamilaadne parandus", "level": 2, "exam": True,
  "task": "See on eksamiülesande moodi programm, kus on **üks süntaksiviga ja kaks loogikaviga**. Õige tulemus: õpilasi on 4, klassi keskmine on 4.25 ja parim õpilane on Kati (5.0).",
  "files": {"opilased.txt": "Mari;5;4\nJaan;3;4\nKati;5;5\nPeeter;4;4\n"},
  "start": 'fail = open("opilased.txt", encoding="UTF-8")\nnimed = []\nkeskmised = []\nfor rida in fail\n    osad = rida.strip().split(";")\n    nimed.append(osad[0])\n    keskmine = (int(osad[1]) + int(osad[2])) / 2\n    keskmised.append(keskmine)\nfail.close()\n\nparim = 0\nfor i in range(len(keskmised)):\n    if keskmised[i] > keskmised[parim]:\n        parim = i\n\nsumma = 0\nfor k in keskmised:\n    summa = k\n\nprint("Õpilasi:", len(nimed))\nprint(f"Klassi keskmine: {summa / len(nimed):.2f}")\nprint("Parim õpilane:", nimed[i], keskmised[parim])\n',
  "tests": [{"nums": [4, 4.25, 5.0], "has": ["parim õpilane: kati"]}, {"files": {"opilased.txt": "Anu;2;3\nBoris;5;5\nCarmen;4;3\n"}, "nums": [3, 3.67, 5.0], "has": ["parim õpilane: boris"]}],
  "hints": ["Süntaksiviga on `for` real.", "Summeerimise mustris on midagi puudu.", "Milline muutuja hoiab parima õpilase indeksit?"],
  "sol": 'fail = open("opilased.txt", encoding="UTF-8")\nnimed = []\nkeskmised = []\nfor rida in fail:\n    osad = rida.strip().split(";")\n    nimed.append(osad[0])\n    keskmine = (int(osad[1]) + int(osad[2])) / 2\n    keskmised.append(keskmine)\nfail.close()\n\nparim = 0\nfor i in range(len(keskmised)):\n    if keskmised[i] > keskmised[parim]:\n        parim = i\n\nsumma = 0\nfor k in keskmised:\n    summa = summa + k\n\nprint("Õpilasi:", len(nimed))\nprint(f"Klassi keskmine: {summa / len(nimed):.2f}")\nprint("Parim õpilane:", nimed[parim], keskmised[parim])\n'},
 {"id": "m8e2", "kind": "kirjuta", "title": "Proovieksam: jooksuvõistlus", "level": 3, "exam": True,
  "task": "Failis `jooks.txt` on igal real `Nimi;Sugu;Vanus;Aeg` (sugu on M või N, aeg minutites). Leia ja väljasta:\n1. osalejate arv\n2. keskmine aeg (2 kohta pärast koma)\n3. kiireim jooksja ja tema aeg\n4. naiste arv ja naiste keskmine aeg\n5. mitu jooksjat jooksis keskmisest kiiremini\n6. **otsing:** küsi kasutajalt nime ja väljasta selle jooksja aeg või `Sellist jooksjat ei ole`.",
  "files": {"jooks.txt": "Kalle;M;34;42.5\nMari;N;28;39.8\nJüri;M;45;51.2\nLiis;N;22;44.0\nToomas;M;30;37.9\nAnu;N;51;55.3\n"},
  "inputs": "Liis",
  "start": '# 1. LUGEMINE (üks kord, seotud listidesse)\nnimed = []\nsood = []\nvanused = []\najad = []\n\n\n# 2. ARVUTUSED\n\n\n# 3. OTSING\n\n',
  "tests": [{"in": ["Liis"], "nums": [6, 45.12, 37.9, 3, 46.37, 4, 44.0], "has": ["toomas"]}, {"in": ["Zorro"], "files": {"jooks.txt": "Aare;M;20;30.0\nBirgit;N;30;40.0\nCarmen;N;40;50.0\n"}, "nums": [3, 40.0, 30.0, 2, 45.0, 1], "has": ["aare", "sellist jooksjat ei ole"]}],
  "hints": ["Alusta ainult lugemisega ja prindi `len(nimed)`. Lisa järgmine samm alles siis, kui see töötab.", "Kiireim tähendab **väikseimat** aega, seega kasuta miinimumi mustrit koos indeksiga.", "Naiste puhul summeeri ja loenda ainult siis, kui `sood[i] == \"N\"`. Enne jagamist kontrolli, et naisi on rohkem kui 0."],
  "sol": '# 1. LUGEMINE\nnimed = []\nsood = []\nvanused = []\najad = []\nfail = open("jooks.txt", encoding="UTF-8")\nfor rida in fail:\n    osad = rida.strip().split(";")\n    nimed.append(osad[0])\n    sood.append(osad[1])\n    vanused.append(int(osad[2]))\n    ajad.append(float(osad[3]))\nfail.close()\n\n# 2. ARVUTUSED\nsumma = 0\nkiireim = 0\nnaisi = 0\nnaiste_summa = 0\nfor i in range(len(ajad)):\n    summa = summa + ajad[i]\n    if ajad[i] < ajad[kiireim]:\n        kiireim = i\n    if sood[i] == "N":\n        naisi = naisi + 1\n        naiste_summa = naiste_summa + ajad[i]\nkeskmine = summa / len(ajad)\n\nkiiremaid = 0\nfor aeg in ajad:\n    if aeg < keskmine:\n        kiiremaid = kiiremaid + 1\n\nprint("Osalejaid:", len(nimed))\nprint(f"Keskmine aeg: {keskmine:.2f} min")\nprint("Kiireim:", nimed[kiireim], ajad[kiireim], "min")\nif naisi > 0:\n    print(f"Naisi: {naisi}, nende keskmine aeg {naiste_summa / naisi:.2f} min")\nprint("Keskmisest kiiremaid:", kiiremaid)\n\n# 3. OTSING\notsitav = input("Keda otsid? ")\nkoht = -1\nfor i in range(len(nimed)):\n    if nimed[i] == otsitav:\n        koht = i\n        break\nif koht == -1:\n    print("Sellist jooksjat ei ole")\nelse:\n    print(nimed[koht], "aeg:", ajad[koht], "min")\n'},
 {"id": "m8e3", "kind": "kirjuta", "title": "Proovieksam: poe müük", "level": 3, "exam": True,
  "task": "Failis `myyk.txt` on igal real `Toode;Kogus;Hind`. Leia ja väljasta:\n1. kogukäive (kogus × hind kõigi toodete kohta kokku)\n2. enim müüdud toode (suurim kogus)\n3. toode, millel on suurim käive, koos selle käibega\n4. toodete keskmine hind (2 kohta pärast koma)\n5. mitu toodet on keskmisest kallimad\n6. **otsing:** küsi toote nime ja väljasta selle toote kogus ja käive või `Sellist toodet ei ole`.",
  "files": {"myyk.txt": "Leib;12;1.89\nPiim;30;0.99\nJuust;5;6.49\nÕunad;18;2.30\nKohv;7;8.90\n"},
  "inputs": "Juust",
  "start": 'tooted = []\nkogused = []\nhinnad = []\n\n',
  "tests": [{"in": ["Juust"], "nums": [188.53, 30, 62.3, 4.11, 2, 5, 32.45], "has": ["piim", "kohv"]}, {"in": ["Sai"], "files": {"myyk.txt": "Kakao;1;10.0\nMahl;3;2.0\n"}, "nums": [16.0, 3, 10.0, 6.0, 1], "has": ["mahl", "kakao", "sellist toodet ei ole"]}],
  "hints": ["Käibe jaoks võid lugemise ajal luua lisalisti: `kaibed.append(kogus * hind)`. Eksamil on uus list lubatud, kui seda on vaja uue näitaja leidmiseks."],
  "sol": 'tooted = []\nkogused = []\nhinnad = []\nkaibed = []\nfail = open("myyk.txt", encoding="UTF-8")\nfor rida in fail:\n    osad = rida.strip().split(";")\n    tooted.append(osad[0])\n    kogused.append(int(osad[1]))\n    hinnad.append(float(osad[2]))\n    kaibed.append(int(osad[1]) * float(osad[2]))\nfail.close()\n\nkoguk = 0\nhinnasumma = 0\nenim = 0\nsuurim_kaive = 0\nfor i in range(len(tooted)):\n    koguk = koguk + kaibed[i]\n    hinnasumma = hinnasumma + hinnad[i]\n    if kogused[i] > kogused[enim]:\n        enim = i\n    if kaibed[i] > kaibed[suurim_kaive]:\n        suurim_kaive = i\nkeskmine_hind = hinnasumma / len(hinnad)\n\nkallimaid = 0\nfor h in hinnad:\n    if h > keskmine_hind:\n        kallimaid = kallimaid + 1\n\nprint(f"Kogukäive: {koguk:.2f} €")\nprint("Enim müüdud:", tooted[enim], kogused[enim], "tk")\nprint(f"Suurim käive: {tooted[suurim_kaive]} {kaibed[suurim_kaive]:.2f} €")\nprint(f"Keskmine hind: {keskmine_hind:.2f} €")\nprint("Keskmisest kallimaid:", kallimaid)\n\notsitav = input("Toode: ")\nkoht = -1\nfor i in range(len(tooted)):\n    if tooted[i] == otsitav:\n        koht = i\n        break\nif koht == -1:\n    print("Sellist toodet ei ole")\nelse:\n    print(f"{tooted[koht]}: {kogused[koht]} tk, käive {kaibed[koht]:.2f} €")\n'},
]})

# ---------------------------------------------------------------- Kontrolltöö 2 (3.12)
# Kontrolltöö näidislahendused on failis kt_lahendused.py, mida avalikku repot ei panda.
try:
    from kt_lahendused import SOL as _KTSOL
except ImportError:
    _KTSOL = {}
KT = "31\n1 4\n2 13\n3 2\n4 -4\n5 -8\n6 -10\n7 9\n8 3\n9 5\n10 15\n11 13\n12 -15\n13 -12\n14 -3\n15 -3\n16 -8\n17 -2\n18 2\n19 4\n20 3\n21 6\n22 13\n23 13\n24 3\n25 4\n26 -4\n27 -2\n28 0\n29 0\n30 2\n31 4\n"

def _kt(text):
    rows = [r.split() for r in text.strip().split("\n")[1:]]
    return [int(a) for a, b in rows], [int(b) for a, b in rows]

def _r2(x):
    return round(x, 2)

_K, _T = _kt(KT)
_avg = sum(_T) / len(_T)
_v1 = [k for k, t in zip(_K, _T) if abs(t - _avg) <= 3]
_ev = [t for k, t in zip(_K, _T) if k % 2 == 0]
_eavg = sum(_ev) / len(_ev)
_v2 = sum(1 for t in _T if t < _eavg)
_neg = [t for t in _T if t < 0]
_v4m = max(_neg)
_v4d = [k for k, t in zip(_K, _T) if t == _v4m]
_mx = max(_T)
_v5 = [x for k, t in zip(_K, _T) if t >= _mx - 2 for x in (k, t)]
_emin = min(_ev)
_emind = [k for k, t in zip(_K, _T) if k % 2 == 0 and t == _emin][0]
_v6 = sum(1 for k, t in zip(_K, _T) if k % 2 == 1 and t < _emin)

LUGE = 'fail = open("kt_2.txt", encoding="UTF-8")\nn = int(fail.readline())\nkuupaevad = []\ntemperatuurid = []\nfor rida in fail:\n    osad = rida.split()\n    if len(osad) < 2:\n        continue\n    kuupaevad.append(int(osad[0]))\n    temperatuurid.append(int(osad[1]))\nfail.close()\n'
START = '# Kontrolltöö 2, variant {v}\n# Failis kt_2.txt: 1. rida = päevade arv, edasi "kuupäev temperatuur"\n\n'

MODULES.append({
"id": "kt", "nr": 9, "title": "Kontrolltöö 2", "prakt": "3.12 · minieksam", "hideSol": True,
"theory": r'''
### Mis see on
Kontrolltöö on **minieksam**: selle eesmärk on anda tagasisidet sinu senisele edenemisele. Õppejõud soovitab teha seda **eksami tingimustel**, nii koodi kui ka abi osas. See tähendab, et kasutada võib kursuse materjale ja oma varasemaid programme, kuid internet ei ole lubatud ja listidega on lubatud ainult `len()`, `range()` ja `append()`. Iga variandi juures on automaatkontroll, kuid **näidislahendusi siin ei ole**, et tagasiside näitaks sinu enda oskusi.

**Variandi valik:** leia jääk, mis tekib sinu üliõpilaskoodi numbrite jagamisel kuuega, ja liida sellele 1. Tulemuseks on arv 1–6. Valmis faili nimeks pane oma nimi ja variandi number (näiteks `mari_maasikas_3.py`) ja saada see e-kirja manusena õppejõule.

### Andmefail kt_2.txt
Esimesel real on päevade arv N. Järgmisel N real on **kuupäev ja temperatuur, eraldatud tühikuga**. Andmed ei pruugi olla terve kuu kohta, kuupäevad ei pea olema järjestikused ega algama 1. kuupäevast.
```out
31
1 4
2 13
3 2
4 -4
...
```

### Lugemine seotud listidesse
Esimese rea võib `readline()` abil eraldi lugeda (see on lihtsaim viis) või failist kustutada. Kui kustutad, kirjuta selle kohta programmi kommentaar.
```py
fail = open("kt_2.txt", encoding="UTF-8")
n = int(fail.readline())          # esimene rida: päevade arv
kuupaevad = []
temperatuurid = []
for rida in fail:
    osad = rida.split()           # tühikute kohalt
    if len(osad) < 2:             # tühi rida jääb vahele
        continue
    kuupaevad.append(int(osad[0]))
    temperatuurid.append(int(osad[1]))
fail.close()
print(len(kuupaevad), "päeva andmed loetud")
```

### Mustrid, mida variandid vajavad
- **paaris kuupäev:** `kuupaevad[i] % 2 == 0`
- **külmakraad / alla nulli:** `temperatuurid[i] < 0` (0 ei ole külmakraad)
- **erinevus keskmisest:** `abs(t - keskmine) <= x`
- **„sobiv teade"**: loenda sobivaid päevi ja kui loendur on pärast tsüklit 0, väljasta teade. **Kui jagad loenduriga, kontrolli enne, et see ei ole 0!**
- **max või min tingimusega** (näiteks ainult negatiivsete või ainult paaris kuupäevade seast): algväärtuseks ei sobi `temperatuurid[0]`, sest see ei pruugi tingimusele vastata. Kasuta lippu või jäta meelde esimese sobiva elemendi indeks.
- **kõik kuupäevad, kui väärtus kordub**: leia kõigepealt max/min väärtus ja käi siis kõik päevad uuesti läbi.

> Iga variandi testid kasutavad ka **teist andmefaili** (teised kuupäevad, võib-olla ilma külmakraadideta), nagu eksamil. Programm peab töötama ka siis.
''',
"quiz": [
 {"q": "Mida trükib see programm?", "code": "rida = \"12 -15\\n\"\nosad = rida.split()\nprint(osad[1], len(osad))", "opts": ["-15 2", "12 -15", "12 2", "-15 3"], "a": 0, "run": True,
  "ex": "`split()` ilma argumendita tükeldab stringi tühikute kohalt ja eemaldab ka reavahetuse. Tulemus on `[\"12\", \"-15\"]`."},
 {"q": "Mida trükib see programm?", "code": "for k in [3, 8, 12, 15]:\n    if k % 2 == 0:\n        print(k)", "opts": ["8\n12", "3\n15", "3\n8\n12\n15", "12"], "a": 0, "run": True,
  "ex": "Paarisarvu jääk 2-ga jagamisel on 0."},
 {"q": "Mida trükib see programm?", "code": "t = [2, 0, 5]\nsumma = 0\nkogus = 0\nfor x in t:\n    if x < 0:\n        summa += x\n        kogus += 1\nprint(summa / kogus)", "opts": ["0", "0.0", "Tekib viga: ZeroDivisionError", "None"], "a": 2, "run": True,
  "ex": "Negatiivseid arve ei ole, seega on `kogus` 0 ja tekib jagamine nulliga. Seepärast küsitakse ülesandes „sobivat teadet\": `if kogus == 0: print(\"Külmakraade ei olnud\")`."},
],
"ex": [
 {"id": "kt1", "kind": "kirjuta", "title": "Variant 1", "level": 2, "exam": True,
  "task": "Leia kõigi temperatuuride aritmeetiline keskmine ja väljasta see. Seejärel väljasta kõik kuupäevad, mil temperatuur ei erinenud keskmisest rohkem kui **x** kraadi võrra. Erinevuse x sisestab kasutaja.",
  "files": {"kt_2.txt": KT}, "inputs": "3", "start": START.format(v=1),
  "tests": [{"in": ["3"], "nums": [_r2(_avg)] + _v1},
            {"in": ["2"], "files": {"kt_2.txt": "4\n3 10\n8 0\n15 5\n20 7\n"}, "nums": [5.5, 15, 20], "numsNot": [3, 8]}],
  "hints": ["Esmalt summa ja keskmine, seejärel teine tsükkel üle kõigi päevade.", "Erinevus mõlemas suunas: `abs(temperatuurid[i] - keskmine) <= x`."],
  "sol": _KTSOL.get("kt1", "")},
 {"id": "kt2", "kind": "kirjuta", "title": "Variant 2", "level": 2, "exam": True,
  "task": "Leia ja väljasta **paaris kuupäevade** temperatuuride keskmine. Seejärel loenda, mitmel päeval **kõigi päevade hulgast** oli temperatuur sellest keskmisest madalam, ja väljasta päevade arv.",
  "files": {"kt_2.txt": KT}, "inputs": "", "start": START.format(v=2),
  "tests": [{"nums": [_r2(_eavg), _v2]},
            {"files": {"kt_2.txt": "5\n2 4\n4 -2\n5 1\n7 0\n10 6\n"}, "nums": [2.67, 3]}],
  "hints": ["Paaris kuupäevade jaoks on vaja eraldi summat ja loendurit.", "Loendamiseks käi läbi kõik päevad, mitte ainult paaris kuupäevad."],
  "sol": _KTSOL.get("kt2", "")},
 {"id": "kt3", "kind": "kirjuta", "title": "Variant 3", "level": 2, "exam": True,
  "task": "Leia ja väljasta nende päevade keskmine temperatuur, mil termomeeter näitas **külmakraade**. Kui külmakraade ei olnud, väljasta sobiv teade.",
  "files": {"kt_2.txt": KT}, "inputs": "", "start": START.format(v=3),
  "tests": [{"nums": [_r2(sum(_neg) / len(_neg))]},
            {"files": {"kt_2.txt": "3\n1 2\n5 0\n9 7\n"}, "nonempty": True}],
  "hints": ["0 ei ole külmakraad, seega on tingimus `t < 0`.", "Kui külmakraade ei olnud, on loendur 0. Enne jagamist kontrolli seda!"],
  "sol": _KTSOL.get("kt3", "")},
 {"id": "kt4", "kind": "kirjuta", "title": "Variant 4", "level": 3, "exam": True,
  "task": "Leia ja väljasta kõige **kõrgem** temperatuur **alla nulli** päevadel ning vastav kuupäev. Kui selliseid päevi oli mitu, väljasta kõik kuupäevad. Kui alla nulli päevi ei olnud, väljasta sobiv teade.",
  "files": {"kt_2.txt": KT}, "inputs": "", "start": START.format(v=4),
  "tests": [{"nums": [_v4m] + _v4d},
            {"files": {"kt_2.txt": "3\n1 2\n5 0\n9 7\n"}, "nonempty": True},
            {"files": {"kt_2.txt": "4\n3 -5\n6 -1\n9 -1\n12 4\n"}, "nums": [-1, 6, 9], "numsNot": [3, 12]}],
  "hints": ["Algväärtus ei saa olla `temperatuurid[0]`, sest see ei pruugi olla alla nulli. Kasuta lippu, näiteks `koht = -1`, ja võta esimene sobiv päev.", "Kui max on leitud, käi päevad uuesti läbi ja väljasta kõik kuupäevad, kus `t == suurim`."],
  "sol": _KTSOL.get("kt4", "")},
 {"id": "kt5", "kind": "kirjuta", "title": "Variant 5", "level": 2, "exam": True,
  "task": "Leia ja väljasta **maksimaalne** temperatuur. Kasutaja sisestab erinevuse **x**. Väljasta kõik temperatuurid koos vastavate kuupäevadega, kui temperatuur ei olnud maksimaalsest madalam rohkem kui x kraadi võrra.",
  "files": {"kt_2.txt": KT}, "inputs": "2", "start": START.format(v=5),
  "tests": [{"in": ["2"], "nums": [_mx] + _v5},
            {"in": ["1.5"], "files": {"kt_2.txt": "4\n1 -3\n4 -1\n9 -6\n20 -2\n"}, "nums": [-1, -1, 4, -2, 20], "numsNot": [9, -6, -3]}],
  "hints": ["Max koos indeksiga, siis teine tsükkel: `if temperatuurid[i] >= suurim - x:`."],
  "sol": _KTSOL.get("kt5", "")},
 {"id": "kt6", "kind": "kirjuta", "title": "Variant 6", "level": 3, "exam": True,
  "task": "Leia ja väljasta **paaris kuupäevade** kõige madalam temperatuur ja vastav kuupäev. Kas mõnel **paaritul** kuupäeval oli temperatuur veel madalam? Mitmel päeval? Väljasta ka nende päevade arv, kusjuures see võib olla 0.",
  "files": {"kt_2.txt": KT}, "inputs": "", "start": START.format(v=6),
  "tests": [{"nums": [_emin, _emind]},
            {"files": {"kt_2.txt": "6\n2 -3\n3 -7\n4 1\n5 -4\n7 -2\n8 -5\n"}, "nums": [-5, 8, 1]}],
  "hints": ["Paaris kuupäevade miinimumi jaoks jäta meelde **esimese paaris kuupäeva** indeks (lipp `koht = -1`).", "Seejärel loenda paaritud kuupäevad, kus `t < madalaim`."],
  "sol": _KTSOL.get("kt6", "")},
]})
