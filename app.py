from flask import Flask, render_template, request #Flask je framework koji prima HTTP zahteve i vraca HTTP odgovore (kljucan za WEB aplikacije)
from quaries import top_10_najskupljih, pretraga_po_autoru, filtriranje_po_ceni, pretraga_po_kategoriji, prosecna_cena_po_kategoriji, broj_knjiga_po_kategoriji, najbolje_ocenjena_knjiga

app = Flask(__name__) #Pravi WEB aplikaciju i govori joj gde se aplikacija nalazi

@app.route("/") #Ovo je ruta URL-a
def index():
    df = top_10_najskupljih()
    
    if df is None:
        return render_template(
            "index.html",
            poruka="Nema knjiga u bazi!"
        )
        
    knjige = df.to_dict(orient="records")
    
    return render_template(
        "index.html",
        knjige=knjige
    )

@app.route("/autor") #Bez ovoga nece obraditi funkciju
def autor():
    autor = request.args.get("autor")
    
    if not autor:
        return render_template(
            "index.html",
            poruka="Niste uneli ime autora!"
        )
        
    df = pretraga_po_autoru(autor)
    
    if df is None:
        return render_template(
            "index.html",
            poruka=f"Nije pronadjena knjiga za autora: {autor}"
        )
        
    knjige = df.to_dict(orient="records")
    
    return render_template(
        "rezultati.html",
        knjige=knjige,
        naslov=f"Knjige autora: {autor}"
    )

@app.route("/cena")
def cena():
    min_cena = request.args.get("min_cena")
    max_cena = request.args.get("max_cena")
    
    if not min_cena or not max_cena:
        return render_template(
            "index.html",
            poruka="Morate uneti i minimalnu i maksimalnu cenu!"
        )
        
    df = filtriranje_po_ceni(float(min_cena), float(max_cena))
    
    if df is None:
        return render_template(
            "index.html",
            poruka=f"Nema knjiga u opsegu {min_cena}-{max_cena}!"
        )
        
    knjige = df.to_dict(orient="records")
    
    return render_template(
        "rezultati.html",
        knjige=knjige,
        naslov=f"Knjige u opsegu {min_cena}-{max_cena}"
    )

@app.route("/kategorija")
def kategorija():
    kategorija = request.args.get("kategorija")
    
    if not kategorija:
        return render_template(
            "index.html",
            poruka="Niste uneli kategoriju!"
        )
        
    df = pretraga_po_kategoriji(kategorija)
    
    if df is None:
        return render_template(
            "index.html",
            poruka=f"Nisu pronadjene knjige za kategoriju: {kategorija}!"
        )    
        
    knjige = df.to_dict(orient="records")
    
    return render_template(
        "index.html",
        knjige=knjige,
        naslov=f"Pronadjene knjige za kategoriju {kategorija}"
    )

@app.route("/statistika")
def statistika():
    df_prosecna = prosecna_cena_po_kategoriji()
    df_broj = broj_knjiga_po_kategoriji()
    df_najbolje = najbolje_ocenjena_knjiga()

    return render_template(
        "statistika.html",
        prosecne_cene=None if df_prosecna is None else df_prosecna.to_dict(orient="records"),
        broj_knjiga=None if df_broj is None else df_broj.to_dict(orient="records"),
        najbolje_ocenjena=None if df_najbolje is None else df_najbolje.to_dict(orient="records")
    )

if __name__ == "__main__":
    app.run(debug=True) #Ovo pokrece lokalni WEB server, a debug=True pokazuje nam greske cim se upali browser

