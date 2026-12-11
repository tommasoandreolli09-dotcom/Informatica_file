from flask import Flask , render_template, url_for, request
app= Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/U19Gold", methods=["GET", "POST"])
def U19Gold():
    if request.method == "POST":
        squadra = request.form["squadra"] 
        return render_template("risposta_U19Gold.html", squadra=squadra)
    else:
        squadra = ""
    squadre_U19Gold = ["", "JBR ROVERETO", "TRENTINO ROPE LAGORAI BASKET", "VIRTUS ALTOGARDA", "NIGHT OWLS TRENTO", "ARTECH EUROPA BOLZANO", "PIANI BOLZANO", "BC GARDOLO", "US BRUNICO", "CHARLY MERANO"]
    return render_template("U19_Gold.html", squadre_U19Gold=squadre_U19Gold, squadra=squadra)
    

@app.route("/U19Silver")
def U19Silver():
    squadre_U19Silver = ["JUNIOR BASKET TRENTO", "JBR ROVERETO", "MAIA MERANO", "BASKET PERGINE", "VALLE DI CAVEDINE BASKET", "PIANI BOLZANO", "TRENTINO ROPE LAGORAI BASKET", "GIALLOBLU ACADEMY", "ROTALIANA BASKET", "NIGHT OWLS TRENTO"]
    return render_template("U19_Silver.html", squadre_U19Silver=squadre_U19Silver)

@app.route("/U17Gold")
def U17Gold():
    squadre_U17Gold = ["PIANI BOLZANO", "MAIA MERANO", "PALLACANESTRO VILLAZZANO", "JBR ROVERETO", "ARTECH EUROPA BOLZANO", "JUNIOR BASKET TRENTO", "BASKET PERGINE", "ROTALIANA BASKET", "VIRTUS ALTOGARDA"]
    return render_template("U17_Gold.html", squadre_U17Gold=squadre_U17Gold)

@app.route("/U17Silver")
def U17Silver():
    squadre_U17Silver = ["JUNIOR BASKET TRENTO", "PALLACANESTRO VILLAZZANO", "PIANI BOLZANO", "VALLE DI CAVEDINE BASKET", "SAN MARCO ROVERETO JBR", "BC GARDOLO", "CHARLY MERANO", "BASKET PERGINE", "ARTECH EUROPA BOLZANO"]
    return render_template("U17_Silver.html", squadre_U17Silver=squadre_U17Silver)

@app.route("/U19GoldGiocatori")
def U19GoldGiocatori():
    giocatori = ["","Luca Pieri", "Andrea Rossi", "Marco Bianchi", "Matteo Conti", "Alessandro Ferrari", "Francesco Galli", "Davide Rinaldi", "Simone Lombardi", "Gabriele Moretti", "Riccardo De Luca"]
    return render_template("U19_Gold_Giocatori.html", giocatori=giocatori)

if __name__ == '__main__':
    app.run( debug=True)