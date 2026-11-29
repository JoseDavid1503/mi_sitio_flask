from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    cursos = ["Administración de Sistemas (ASIR)", "Desarrollo Web (DAW)", "Python con Flask"]
    return render_template("home.html", cursos=cursos)


@app.route("/about/")
def about():
    return render_template("about.html")


@app.route("/contacto/")
def contacto():
    return render_template("contacto.html")


@app.route("/hola/<nombre>/")
def saludo(nombre):
    return render_template("saludo.html", nombre=nombre)


@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)