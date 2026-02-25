from flask import Flask
from flask_cors import CORS
import numpy as np

app = Flask(__name__)
CORS(app)

@app.route("/")
def inicio():
    return "Hola desde el servidor Flask"

@app.route('/notas/<n1>/<n2>/<n3>')
def notas(n1, n2, n3):
    n1 = float(n1)
    n2 = float(n2)
    n3 = float(n3)
    promedio = (n1 * 0.30) + (n2 * 0.30) + (n3 * 0.40)
    return "El promedio es: " + str(promedio)

@app.route('/edades/<edad>')
def edades(edad):
    edad = int(edad)
    if edad < 18:
        mensaje = "Menor de edad"
    elif edad >= 18 and edad < 60:
        mensaje = "Adulto"
    else:
        mensaje = "Adulto mayor"
    return mensaje

@app.route('/arreglos/<valores>/<col>/<fil>')
def arreglos(valores, col, fil):
    valores = int(valores)
    col = int(col)
    fil = int(fil)

    vector = np.random.randint(valores, size=col)
    matriz = np.random.randint(valores, size=(col, fil))

    return (
        "Vector generado: " + str(vector) +
        "<br>Matriz generada:<br>" + str(matriz)
    )

if __name__ == "__main__":
    app.run(debug=True)
