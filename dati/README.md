# Pirmais modelis no nulles

Projekts iztīra datus par laptopiem un apmāca modeli, kas pēc datora parametriem nosaka tā cenas grupu: **lēts**, **vidējs** vai **dārgs**.

## Kas vajadzīgs

- Python 3.11 vai jaunāks
- bibliotēkas "pandas" un "scikit-learn"

```
python -m pip install pandas scikit-learn
```

## Kā palaist

1. Lejupielādē repozitoriju un atarhivē to.
2. Atver terminālu projekta mapē.
3. Palaid skriptus šādā secībā:

```
python 01_tirisana.py
python 02_modelis.py
```

Pirmais skripts nolasa "dati/laptopData.csv", izvada, cik rindu izmests un kāpēc, un saglabā "tirs.csv". Oriģinālo failu tas nemaina.

Otrais skripts nolasa "tirs.csv", apmāca lēmumu koku un izvada precizitāti, bāzes līniju, divas svarīgākās kolonnas un modeļa kļūdas.

## Rezultāts

Modeļa precizitāte uz testa datiem ir 78,4 %, bet bāzes līnija ir 34,7 %. Rezultātu skaidrojums ir failā rezultati.md

## Struktūra

```
dati/
  laptopData.csv    oriģinālie dati no Kaggle
  AVOTS.txt         datu avots un lejupielādes datums
01_tirisana.py      datu tīrīšana
02_modelis.py       modeļa apmācība un pārbaude
tirs.csv            iztīrītie dati
rezultati.md        rezultāti un pašvērtējums
README.md           šis fails
```
