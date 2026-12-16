from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

MAPE = Path(__file__).parent
#IEVADE = Path(r"C:\Users\mrbek\Documents\Pirmais modelis no nulles\tirs.csv")
IEVADE = MAPE / "tirs.csv"

# Nolasa jau iztīrītos datus, ko izveidoja 01_tirisana.py.
df = pd.read_csv(IEVADE)

# 1. Ko prognozē 

# Sadala cenu trīs grupās, jo precīzas cenas gandrīz visas ir dažādas un "biežākā atbilde" tad neko nenozīmētu.
df["CenasGrupa"] = pd.cut(
    df["Price"],
    bins=[0, 40000, 70000, float("inf")],
    labels=["lēts", "vidējs", "dārgs"],
    right=False,
).astype(str)
y = df["CenasGrupa"]

# 2. No kā prognozē 

# Izvēlas kolonnas, ko modelis var redzēt. Price šeit nav, jo no tās ir izveidota atbilde.
pazimes = ["Company", "TypeName", "OpSys", "Ram", "Weight", "Inches", "SSD", "ScreenWidth"]

# Pārvērš teksta kolonnas par 0/1 kolonnām (piemēram, TypeName_Gaming), jo scikit-learn modelis strādā tikai ar skaitļiem.
X = pd.get_dummies(df[pazimes])

# 3. Treniņa un testa dati 

# Atliek 20 % rindu testam, lai modeli pārbaudītu ar datoriem, ko tas nav redzējis. stratify=y saglabā vienādas grupu proporcijas abās daļās, un random_state=42 katru reizi dod to pašu sadalījumu.
X_trenins, X_tests, y_trenins, y_tests = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Modeļa apmācība

# Apmāca decision tree; max_depth=5 atļauj ne vairāk kā 5 jautājumus pēc kārtas, lai tree neiemācītos datus no galvas.
modelis = DecisionTreeClassifier(max_depth=5, random_state=42)
modelis.fit(X_trenins, y_trenins)

# 5. Precizitāte un bāzes līnija

# Aprēķina, kādu daļu testa datoru modelis ielika pareizajā cenas grupā.
modela_precizitate = modelis.score(X_tests, y_tests)

# Atrod biežāko grupu treniņa datos un aprēķina precizitāti, ja testā vienmēr nosauktu tikai to.
biezaka = y_trenins.mode()[0]
bazes_precizitate = (y_tests == biezaka).mean()

print("Modeļa rezultāti")
print(f"Treniņa rindas: {len(X_trenins)}, testa rindas: {len(X_tests)}")
print(f"Modeļa precizitāte:           {modela_precizitate:.1%}")
print(f"Bāzes līnija (vienmēr '{biezaka}'): {bazes_precizitate:.1%}")

# Procentpunkti ir divu procentu starpība.
starpiba = (modela_precizitate - bazes_precizitate) * 100
if starpiba > 0:
    print(f"Modelis PĀRSPĒJ bāzes līniju par {starpiba:.1f} procentpunkti.")
else:
    print(f"Modelis NEPĀRSPĒJ bāzes līniju (starpība {starpiba:.1f} procentpunkti).")

# 6. Svarīgākās kolonnas

# Paņem katras kolonnas svarīgumu, visu kolonnu svarīgumi kopā ir 1.
svarigums = pd.Series(modelis.feature_importances_, index=X.columns)

# Saskaita kopā vienas sākotnējās kolonnas daļas, piemēram, TypeName_Gaming un TypeName_Notebook pieder pie TypeName.
svarigums = svarigums.groupby(lambda nosaukums: nosaukums.split("_")[0]).sum()
svarigums = svarigums.sort_values(ascending=False)

print("\nDivas svarīgākās kolonnas:")
for vieta, (kolonna, vertiba) in enumerate(svarigums.head(2).items(), start=1):
    print(f"  {vieta}. {kolonna} ({vertiba:.1%})")
