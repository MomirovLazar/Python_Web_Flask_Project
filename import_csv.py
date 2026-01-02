from pathlib import Path
import pandas as pd
import logging
import sqlite3

#Novi nacin za koriscenje putanji - BASE_DIR - folder u kome se nalaze ostali pod folderi i fajlovi
BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "DATA" / "books.csv"
DB_PATH = BASE_DIR / "books_data.db"

logging.basicConfig(filename="app.log", level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")

def import_books_from_csv():
    if not CSV_PATH.exists():
        logging.error("CSV fajl ne postoji!")
        print("CSV fajl ne postoji!")
        return
    
    df = pd.read_csv(CSV_PATH)
    
    if df.empty:
        logging.warning("CSV fajl je prazan!")
        print("CSV fajl je prazan!")
        return
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    inserted = 0
    
    for _, row in df.iterrows():
        try:
            cursor.execute("""
                INSERT INTO books (
                    naslov, autor, kategorija, cena, ocena, dostupnost
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                row["naslov"],
                row["autor"],
                row["kategorija"],
                float(row["cena"]),
                float(row["ocena"]),
                int(row["dostupnost"])
            ))
            
            inserted += 1
            
        except Exception as e:
            logging.error(f"Greska: {e}")
    
    conn.commit()
    conn.close()
    
    logging.info(f"Ubaceno {inserted} knjiga iz CSV-a.")
    print(f"Uspesno ubaceno {inserted} knjiga u bazu.")

if __name__ == "__main__":
    import_books_from_csv()