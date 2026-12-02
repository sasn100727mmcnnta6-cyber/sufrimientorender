from flask import Flask, render_template, request, redirect
import sqlite3
from pathlib import Path

app = Flask(__name__, static_folder="Imagenes")
BASE_DIR = Path(__file__).resolve().parent
BD_PATH = BASE_DIR / "inscripciones.db"


# Crear la base de datos y la tabla
def crear_base_datos():
    conexion = sqlite3.connect(BD_PATH)
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inscripcion (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            edad INTEGER,
            deporte TEXT,
            categoria TEXT,
            telefono TEXT,
            correo TEXT
        )
    """)

    conexion.commit()
    conexion.close()


# Mostrar las inscripciones
@app.route("/")
def inicio():
    conexion = sqlite3.connect(BD_PATH)
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM inscripcion")
    inscripciones = cursor.fetchall()

    conexion.close()

    return render_template("index.html", inscripciones=inscripciones)


# Guardar una inscripción
@app.route("/inscribir", methods=["POST"])
def inscribir():
    nombre = request.form["nombre"]
    edad = request.form["edad"]
    deporte = request.form["deporte"]
    categoria = request.form["categoria"]
    telefono = request.form["telefono"]
    correo = request.form["correo"]

    conexion = sqlite3.connect(BD_PATH)
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO inscripcion
        (nombre, edad, deporte, categoria, telefono, correo)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (nombre, edad, deporte, categoria, telefono, correo))

    conexion.commit()
    conexion.close()

    return redirect("/")


# Eliminar una inscripción
@app.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    conexion = sqlite3.connect(BD_PATH)
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM inscripcion WHERE id = ?", (id,))

    conexion.commit()
    conexion.close()

    return redirect("/")


crear_base_datos()
# Iniciar el programa
if __name__ == "__main__":
    app.run(debug=True)
