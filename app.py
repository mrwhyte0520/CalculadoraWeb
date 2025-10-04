from flask import Flask, render_template, request, session

app = Flask(__name__)
app.secret_key = "secreto123"  

@app.route("/", methods=["GET", "POST"])
def calculos():
    if "operacion" not in session:
        session["operacion"] = ""

    resultado = ""

    if request.method == "POST":
        boton = request.form.get("boton")

        if boton == "C":  
            session["operacion"] = ""
        elif boton == "=": 
            try:
                resultado = str(eval(session["operacion"]))
                session["operacion"] = resultado  
            except:
                resultado = "Error"
                session["operacion"] = "ERROR"
        else:
            session["operacion"] += boton  

    return render_template(
        "index.html",
        resultado=session["operacion"]
    )

if __name__ == "__main__":
    app.run(debug=True)