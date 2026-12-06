from flask import Flask , render_template, url_for
app= Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/U19Gold")
def U19Gold():
    return render_template("U19_Gold.html")

@app.route("/U19Silver")
def U19Silver():
    return render_template("U19_Silver.html")

@app.route("/U17Gold")
def U17Gold():
    return render_template("U17_Gold.html")

@app.route("/U17Silver")
def U17Silver():
    return render_template("U17_Silver.html")

@app.route("/U19GoldGiocatori")
def U19GoldGiocatori():
    return render_template("U19_Gold_Giocatori.html")

if __name__ == '__main__':
    app.run( debug=True)