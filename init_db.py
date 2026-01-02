import sqlite3
from pathlib import Path
import logging

DB_PATH = Path("books_data.db")

logging.basicConfig(filename="app.log", level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    naslov TEXT,
    autor TEXT,
    kategorija TEXT,
    cena REAL,
    ocena REAL,
    dostupnost INTEGER
)
""")

conn.commit()
conn.close()

logging.info("Baza je inicijalizovana!")
print("Baza je inicijalizovana!")
