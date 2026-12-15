from pathlib import Path

import pandas as pd

MAPE = Path(__file__).parent
IEVADE = MAPE / "dati" / "laptopData.csv"
IZVADE = MAPE / "tirs.csv"

#Apakšā ir path, ko izmantoju lokāli, lai testētu.

#MAPE = Path(__file__).parent
#IEVADE = Path(r"C:\Users\mrbek\Documents\Pirmais modelis no nulles\laptopData.csv")
#IZVADE = Path(r"C:\Users\mrbek\Documents\Pirmais modelis no nulles\tirs.csv")

# Nolasa neapstrādātos datus atmiņā, jo oriģinālais fails dati/laptopData.csv jāatstāj nemainīts.
df = pd.read_csv(IEVADE)
sakuma = len(df)

# 1. Nevajadzīgu rindu izmešana

# Izmet kolonnu "Unnamed: 0", jo tas ir tikai rindas numurs, kura dēļ vienādas rindas izskatās atšķirīgas.
df = df.drop(columns="Unnamed: 0")

# Izņem rindas, kurās visas kolonnas ir tukšas, jo šajā failā ir rindas bez nekādiem datora datiem.
pirms = len(df)
df = df.dropna(how="all")
tuksas = pirms - len(df)

# Izmet atkārtotas rindas, jo daži datori šeit ierakstīti vairākas reizes un varētu nonākt gan treniņa, gan testa datos.
pirms = len(df)
df = df.drop_duplicates()
dublikati = pirms - len(df)

# Izmet rindas ar "?" vērtību, jo kolonnās Inches, Memory un Weight tā ir apzīmēti trūkstoši dati, kurus pandas neatpazīst kā tukšus.
pirms = len(df)
df = df[~(df == "?").any(axis=1)]
jautajumzimes = pirms - len(df)

# 2. Datu tipu labošana

# Noņem "GB" un pārvērš RAM par veselu skaitli, jo "8GB" ir teksts un modelis ar to nevarēs rēķināt.
df["Ram"] = df["Ram"].str.replace("GB", "").astype(int)

# Noņem "kg" un pārvērš svaru par decimālskaitli, jo "1.37kg" failā ir saglabāts kā teksts.
df["Weight"] = df["Weight"].str.replace("kg", "").astype(float)

# Pārvērš ekrāna izmēru par decimālskaitli, jo vienas "?" vērtības dēļ visa kolonna tika nolasīta kā teksts.
df["Inches"] = df["Inches"].astype(float)

# 3. Neiespējamu vērtību izmešana 

# Atstāj tikai ekrānus no 10 līdz 19 inches, jo failā ir laptopi ar 24 līdz 35,6 inch ekrānu, kas, visticamāk, ir kļūdas.
pirms = len(df)
df = df[df["Inches"].between(10, 19)]
slikts_ekrans = pirms - len(df)

# Atstāj tikai svaru no 0,5 līdz 5 kg, jo failā ir dators ar svaru 0,0002 kg un 14 collu dators ar svaru 11,1 kg.
pirms = len(df)
df = df[df["Weight"].between(0.5, 5)]
slikts_svars = pirms - len(df)

# 4. Formāta sakārtošana

# Aizstāj Mac OS X ar macOS, jo tā ir tā pati operētājsistēma ar dažādiem nosaukumiem.
df["OpSys"] = df["OpSys"].replace("Mac OS X", "macOS")

# Izveido kolonnu SSD, 1 = ir, 0 = nav, jo Memory vienā vietā sajauc diska izmēru un veidu, piemēram, "128GB SSD +  1TB HDD".
df["SSD"] = df["Memory"].str.contains("SSD").astype(int)

# Izvelk ekrāna platumu pikseļos, jo ScreenResolution satur gan tekstu, gan skaitļus.
df["ScreenWidth"] = df["ScreenResolution"].str.extract(r"(\d+)x\d+", expand=False).astype(int)

# 5. Saglabāšana un atskaite 

# Saglabā rezultātu jaunā failā bez rindu numuriem, lai atkal nerastos lieka Unnamed: 0 kolonna.
df.to_csv(IZVADE, index=False)

beigas = len(df)
izmestas = tuksas + dublikati + jautajumzimes + slikts_ekrans + slikts_svars

print("Datu tīrīšanas rezultāti")
print(f"Rindas sākumā:                {sakuma}")
print(f"Tukšas rindas:               -{tuksas}")
print(f"Dublikāti:                   -{dublikati}")
print(f"Rindas ar '?':               -{jautajumzimes}")
print(f"Neiespējams ekrāna izmērs:   -{slikts_ekrans}")
print(f"Neiespējams svars:           -{slikts_svars}")
print(f"Kopā izmestas:                {izmestas}")
print(f"Rindas tīrīsanas beigās:      {beigas}")
print(f"Pārbaude: {sakuma} - {izmestas} = {sakuma - izmestas}")
print(f"Saglabāts: {IZVADE.name}")