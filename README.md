WEB aplikacija za prikaz, pretragu i analizu knjiga koriscenjem Flask, SQLite i pandas biblioteka.

Funkcionalnosti:
1.Prikaz TOP 10 najskupljihi knjiga
2.Pretraga po autoru
3.Pretraga knjiga po kategoriji
4.Filtriranje knjiga po cenovnom opsegu
5.Statistika:
    · prosecna cena po kategoriji
    · broj knjiga po kategoriji
    · najbolje ocenjena knjiga
6.Uvoz podataka iz CSV fajla
7.WEB interfejs sa formama i tabelama

▶️ Pokretanje aplikacije

Kloniraj repozitorijum:

git clone https://github.com/tvoje-ime/books-web-app.git
cd books-web-app

Instaliraj zavisnosti:

pip install -r requirements.txt

Inicijalizuj bazu:

python init_db.py

Uvezi podatke iz CSV fajla:

python import_csv.py

Pokreni aplikaciju:

python app.py

Otvori u browseru:

http://127.0.0.1:5000

📂 Struktura projekta
books_web_app/
├── app.py
├── quaries.py
├── init_db.py
├── import_csv.py
├── books.csv
├── templates/
├── static/
└── README.md

👨‍💻 Autor : Lazar Momirov