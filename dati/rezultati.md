# Rezultāti

## 1. Kas ir šie dati un no kurienes tie nāk?

Dati ir par laptopiem: ražotājs, tips, ekrāns, procesors, RAM, disks, videokarte, operētājsistēma, svars un cena. Datu kopu „Uncleaned Laptop Price dataset” ielādēju no Kaggle.Pēc autora apraksta dati savākti no interneta veikala. Sākotnējā failā ir 1303 rindas un 12 kolonnas. Kaggle lapā nav norādīta valūta, bet cik es sapratu cenas ir Indijas rūpijās.

## 2. Kas ar datiem bija nepareizi, un ko es izdarīju?

| Problēma | Izmestas rindas | Kāpēc |
|---|---|---|
| Pilnībā tukšas rindas | 30 | Tajās nav nekādu datu |
| Duplikāti | 29 | Viens un tas pats dators varētu nonākt gan treniņa, gan testa datos |
| ''?'' vērtības vietā | 3 | Īstā vērtība nav zināma |
| Nereāls ekrāna izmērs (24–35,6 collas) | 9 | laptopiem tik lielu ekrānu nav |
| Nereāls svars (0,0002 kg vai vairāk par 5 kg) | 9 | Visticamāk, ievades kļūdas |
| **Kopā** | **80** | No 1303 rindām palika 1223 |

Vēl, izdarīju šīs lietas, neizmetot rindas:

- izmetu kolonnu "Unnamed: 0", jo tas ir tikai rindas numurs;
- "Ram" ("8GB"), "Weight" ("1.37kg") un "Inches" pārvērtu no teksta par skaitļiem;
- "Mac OS X" un "macOS" apvienoju vienā nosaukumā;
- no teksta izveidoju divas jaunas kolonnas: "SSD" (ir vai nav) un "ScreenWidth" (ekrāna platums pikseļos).

## 3. Ko modelis prognozē, un cik labi?

Modelis pēc datora specifikācijām nosaka, kurā cenas grupā tas ir:

- **lēts**: zem 40 000 
- **vidējs**: no 40 000 līdz 70 000 (neieskaitot)
- **dārgs**: 70 000 un vairāk

Izmantoju decision tree ("DecisionTreeClassifier"). Tas mācījās no 978 datoriem, un to pārbaudīju ar 245 datoriem, ko tas nebija redzējis.

Lai noteiktu bāzes līniju visem datoriem liku cenas grupu lēts, kas sanāca 85 datori no 245,jeb 34,7% no visiem datoriem. Mans modelis beigās precīzi noteica 192 no 245 datoriem, jeb 78,4% no visiem datoriem. Takā modelis pārspēj bāzes līniju par 43,7 procentpunktiem es teiktu, ka tas prognozē diezgan labi. Tomēr tas kļūdās apmēram vienā no pieciem gadījumiem, ar citu random sadalījumu precizitāte būtu nedaudz citādāka.

## 4. Kuras divas kolonnas bija svarīgākās, un vai tas ir loģiski?

Divas svarīgākās kolonnas bija RAM(53,6%) un TypeName(22,6%).

Tas ir loģiski, jo datoriem ar 4 GB RAM cenas mediāna ir ap 26 600, ar 8 GB ap 59 300, bet ar 16 GB ap 100 700. Arī tips norāda, kam dators paredzēts: parastam „Notebook” mediāna ir ap 37 200, bet spēļu datoram ap 79 000.

Tas it loģiski, jo datoriem, kuriem bija zemāks RAM daudzums, bieži vien bija sliktākas komponentes un līdz ar to tie arī bija lētāki. Datoriem ar 4 GB RAM cenas mediāna bija aptuveni 26000, ar 8 GB aptuveni 59300 un 16 GB 100700. Protams, tas nenozīmē, ka tieši RAM rada visu cenas starpību. Datoriem ar daudz RAM bieži vien arī ir labākas komponentes, tāpēc RAM daļēji parāda, cik jaudīgs ir viss dators. Tips arī bija svarīgs, jo tas parādīja, kam dators paredzēts, piemērām, parasts notebook būs vaājāks nekā gaming laptops, līdz ar to tajā būs vājākas komponentes un, tas būs lētāks. Tas nenozīmē, ka tieši RAM rada visu cenas starpību. Datoriem ar daudz RAM bieži vien arī ir labākas komponente, tāpēc RAM daļēji parāda, cik jaudīgs ir viss dators.

## 5. Viena konkrēta rinda, kurā modelis kļūdījās

"tirs.csv" 282. rinda (virsraksts ir 1. rinda):

| Ražotājs | Tips | Procesors | RAM | Videokarte | Svars | Cena | Pareizi | Modelis |
|---|---|---|---|---|---|---|---|---|
| Dell | Notebook | Intel Core i7 7700HQ | 8 GB | Nvidia GeForce GTX 1050 | 2,0 kg | 97 449 | dārgs | vidējs |

Modelis redzēja parastu „Notebook” ar 8 GB RAM, Full HD ekrānu un 2 kg svaru. Lielākā daļa šādu datoru treniņa datos (71 %) bija vidēji dārgi, tāpēc tas atbildēja „vidējs”.

Manuprāt, modelis kļūdījās, jo tas neredz visu, kas šo datoru sadārdzina. Procesoru un videokarti es modelim nedevu(procesoru un videokarti modelim nedevu, jo tajās kolonnās ir vairāk nekā 100 dažādu teksta vērtību.) un datos vispār nav norādīta modeļa sērija. Vēl divi Dell „Notebook” datori ar 8 GB RAM un GTX videokarti arī maksā 93 187 un 109 011, bet citu ražotāju līdzīgiem datoriem mediāna ir tikai ap 46 800. Līdz ar to, šī, visticamāk, ir dārgāka Dell sērija.

## 6. Ko ar šo modeli NEDRĪKST darīt?

Šo modeli nedrīkst izmantot, lai noteiktu cenu lietotam laptopam Latvijā.

- Datos nav ne datora vecuma, ne stāvokļa, ne akumulatora nolietojuma, bet lietotam datoram tas cenu ietekmē ļoti daudz.
- Dati ir novecojuši: biežākais procesors tajos ir Intel Core i5-7200U, kas iznāca 2016. gadā, un nav neviena datora ar Windows 11.
- Cenas nav no Latvijas tirgus, un modelis nosaka tikai grupu, nevis summu.

Ja kāds, kas grib pārdot savu laptop, uzticētoties manam modelim, ieliktu sludinājumu, viņš varētu prasīt nepareizu cenu un zaudēt naudu vai, visticamāk, neatrast pircēju.

## Pašvērtējums

Man, darot patstāvīgo darbu, izdevās iztīrīt datus un izveidot modeli, kas spēj ar 78,4% precizitāti noteikt laptopu cenu grupu un pārspēj bāzes līniju, kā arī labāk izprast kā modeli jāveido. Man neizdevās parezi nolasīt darba iesniegšanas termiņu :D. Neizdevās panāk to, ka modelis labi atšķir vidēji dārgos modeļus un sākumā bija grūtāk atcerēties python, jo to kādu laiku nebiju izmantojis un saprast, kurus datus tīrīšanā atstāt un, kurus nē, piemēram, videokartes un procesorus. Nākamreiz, es mēģinātu modelim izmantot arī videokartes un procesoru datus, kā arī modei iztestētu ar vairākaiem datu sadalījumiem nevis takā šoreiz, tikai ar vienu. 