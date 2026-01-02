#Vazno je da znas da ovaj quaries je drugaciji od CLI quariesa, zato sto od sada nema printova, imaju samo returnovi, stoga ako nema koji podatak da se vrati ide return none, a ako ima return df

from pathlib import Path
import pandas as pd
import sqlite3
import logging

DB_PATH = Path("books_data.db")
LOG_FILE = "app.log"
logging.basicConfig(filename=LOG_FILE, level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")

def top_10_najskupljih():
    conn = sqlite3.connect(DB_PATH)
    query = "SELECT naslov, autor, cena, ocena, kategorija FROM books ORDER BY cena DESC LIMIT 10"
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        logging.info("Baza je prazna!")
        return None
        
    logging.info("Pronadjeno 10 najskupljih!")
  
    return df
    
def pretraga_po_autoru(autor):
    conn = sqlite3.connect(DB_PATH)
    query = "SELECT naslov, autor, cena, ocena, kategorija FROM books WHERE autor LIKE ?"
    df = pd.read_sql_query(query, conn, params=(f"%{autor}%",))
    conn.close()
    
    if df.empty:
        logging.info("Baza je prazna!")
        return None
    
    logging.info(f"Pronadjene knjige od autora {autor}!")
    
    return df
    
def pretraga_po_kategoriji(kategorija):
    conn = sqlite3.connect(DB_PATH)
    query = "SELECT naslov, autor, cena, ocena, kategorija FROM books WHERE kategorija LIKE ?"
    df = pd.read_sql_query(query, conn, params=(f"%{kategorija}%", ))
    conn.close()
    
    if df.empty:
        logging.info("Baza je prazna!")
        return None
        
    logging.info(f"Pronadjene knjige kategorije {kategorija}!")
    
    return df
    
def filtriranje_po_ceni(min_cena, max_cena):
    conn = sqlite3.connect(DB_PATH)
    query = "SELECT naslov, autor, cena, ocena, kategorija FROM books WHERE cena BETWEEN ? AND ? ORDER BY cena ASC"
    df = pd.read_sql_query(query, conn, params=(min_cena, max_cena,))
    conn.close()
    
    if df.empty:
        logging.info("Baza je prazna!")
        return None
        
    logging.info(f"Pronadjene su knjige cije su cene {min_cena}-{max_cena}!")
    
    return df
    
def sortiranje_po_ceni(smer):
    if smer not in ("asc", "desc"):
        logging.warning(f"Neispravan smer sortiranja: {smer}")
        return None
        
    conn = sqlite3.connect(DB_PATH)
    query = f"SELECT naslov, autor, cena, ocena, kategorija FROM books ORDER BY cena {smer.upper()}"
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        logging.info("Baza je prazna!")
        return None
        
    logging.info(f"Knjige su sortirane po smeru {smer.upper()}!")
    
    return df 
    
def prosecna_cena_po_kategoriji(kategorija):
    conn = sqlite3.connect(DB_PATH)
    #ROUND(AVG(cena), 2), za tu izabranu kategori, radimo prosec cena njenih clanova, 2 - oznacava broj decimala, AS - kao
    query = """
    SELECT kategorija, ROUND(AVG(cena), 2) AS prosecna_cena
    FROM BOOKS
    GROUP BY kategorija
    ORDER BY prosecna_cena DESC
    """

    df = pd.read_sql_query(query, conn)
    conn.close()

    if df.empty:
        return None
    
    return df

def broj_knjiga_po_kategoriji(kategorija):
    conn = sqlite3.connect(DB_PATH)
    query = """
    SELECT kategorija, COUNT(*) AS broj_knjiga
    FROM BOOKS
    ORDER BY broj_knjiga DESC
    """

    df = pd.read_sql_query(conn, query)
    conn.close()

    if df.empty():
        return None

    return df

def najbolje_ocenjena_knjiga(ocena):
    conn = sqlite3.connect(DB_PATH)
    query = "SELECT * FROM books ORDER BY ocena DESC LIMIT 1"
    df = pd.read_sql_query(query, conn)
    conn.close()

    if df.empty():
        return None
    
    return df

