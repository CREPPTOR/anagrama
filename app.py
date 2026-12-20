
from flask import Flask, render_template, request, session, redirect, send_from_directory, url_for
import random

app = Flask(__name__, template_folder=".", static_folder=None)
app.secret_key = "clave_juego_anagramas"

palabras = [
    "python",
    "gato",
    "perro",
    "teclado",
    "computador",
    "ventana",
    "programacion",
    "escuela"
]

def desordenar(palabra):
    letras = list(palabra)
    random.shuffle(letras)
    resultado = "".join(letras)

    while resultado == palabra:
        random.shuffle(letras)
        resultado = "".join(letras)

    return resultado

@app.route("/style.css")
def style():
    return send_from_directory(app.root_path, "style.css", mimetype="text/css")

@app.route("/", methods=["GET", "POST"])
def inicio():
    if "palabras_pendientes" not in session:
        session["puntos"] = 0
        session["vidas"] = 3
        orden = palabras.copy()
        random.shuffle(orden)
        session["palabra"] = orden.pop()
        session["palabras_pendientes"] = orden
        session["anagrama"] = desordenar(session["palabra"])
        session["terminado"] = False
        session["perdido"] = False

    session.setdefault("vidas", 3)
    session.setdefault("perdido", False)

    mensaje = ""
    tipo_mensaje = ""

    if request.method == "POST" and not session["terminado"]:
        respuesta = request.form.get("respuesta", "").strip().lower()

        if respuesta == session["palabra"]:
            session["puntos"] += 10
            mensaje = "¡Correcto! Ganaste 10 puntos."
            tipo_mensaje = "exito"

            pendientes = session["palabras_pendientes"]
            if pendientes:
                session["palabra"] = pendientes.pop()
                session["palabras_pendientes"] = pendientes
                session["anagrama"] = desordenar(session["palabra"])
            else:
                session["terminado"] = True
                session.pop("palabra")
                session.pop("anagrama")

        else:
            session["vidas"] -= 1
            mensaje = "Respuesta incorrecta. Inténtalo otra vez."
            tipo_mensaje = "error"
            if session["vidas"] == 0:
                session["terminado"] = True
                session["perdido"] = True

    return render_template(
        "index.html",
        anagrama=session.get("anagrama"),
        puntos=session["puntos"],
        vidas=session["vidas"],
        mensaje=mensaje,
        tipo_mensaje=tipo_mensaje,
        terminado=session["terminado"],
        perdido=session["perdido"]
    )

@app.route("/reiniciar")
def reiniciar():
    session.clear()
    return redirect(url_for("inicio"))

if __name__ == "__main__":
    app.run(debug=True)
