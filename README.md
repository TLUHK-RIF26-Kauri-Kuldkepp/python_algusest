# Python algusest

Harjutuskeskkond Tallinna Ülikooli Haapsalu kolledži aine **HKI5025.HK Programmeerimise alused** jaoks. Keskkond töötab täielikult brauseris ja selle kasutamiseks ei pea midagi installima.

**Ava siit:** see on GitHub Pagesi aadress (vt allpool).

## Mis seal on

- 9 moodulit, mis järgivad praktikume: muutujad, tingimuslaused, tsüklid, stringid ja listid, listide algoritmid, failid, funktsioonid, test ja eksam ning kontrolltöö 2
- igas moodulis on teooria koos näidetega, mida saab liivakastis proovida
- „Kontrolli ennast": küsimused tüübist „mida see kood trükib?" (sobib paberil tehtavaks testiks valmistumiseks)
- ülesanded: **paranda vead** (vigane kood) ja **kirjuta ise**, mõlemal juhul automaatse kontrolliga, mis kasutab mitut andmekomplekti
- vead selgitatakse eesti keeles ja eksamireeglite rikkumisel (`max()`, `sum()`, `sort()` jne) antakse hoiatus

Python töötab brauseris [Pyodide](https://pyodide.org) abil, mis laaditakse esimesel avamisel internetist (umbes 10 MB). Edenemine salvestub iga kasutaja enda brauserisse.

## Muutmine

Leht `index.html` ehitatakse kaustas `src/` olevatest failidest:

| Fail | Sisu |
|---|---|
| `src/content.py` | kogu õppesisu: teooria, küsimused, ülesanded, testid, vihjed, lahendused |
| `src/template.html` | lehe kujundus ja programm (redaktor, Pythoni käivitamine, testija) |
| `src/build.py` | paneb need kaks kokku ja kirjutab `index.html` |
| `src/check.py` | kontrollib, et iga lahendus läbib testid, iga vigane kood kukub läbi ja küsimuste vastused vastavad Pythoni päris väljundile |

Pärast muutmist:

```bash
python src/check.py      # peab lõppema: probleeme 0
python src/build.py      # uuendab index.html
git add -A && git commit -m "Kirjelda muudatust" && git push
```

GitHub Pages uuendab lehte ise mõne minuti jooksul pärast `push`-i.

Kontrolltöö näidislahendused on failis `src/kt_lahendused.py`, mida repos **ei ole** (vt `.gitignore`), et need ei jõuaks avalikult kursusekaaslasteni.
