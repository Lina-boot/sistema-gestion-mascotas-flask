from functools import wraps
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# CREAR BASE DE DATOS
conexion = sqlite3.connect("mascotas.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS registros (
               
id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    especie TEXT
)
""")

conexion.commit()
conexion.close()


# MOSTRAR Y GUARDAR
@app.route("/", methods=["GET", "POST"])
def inicio():

    conexion = sqlite3.connect("mascotas.db")
    cursor = conexion.cursor()

    # GUARDAR
    if request.method == "POST":
        print("ENTRÓ AL POST")

        nombre = request.form["nombre"]
        especie = request.form["especie"]

        cursor.execute("""
        INSERT INTO registros (nombre, especie)
        VALUES(?, ?)
        """, (nombre, especie))


        conexion.commit()

    # CONSULTAR
    cursor.execute("""
    SELECT * FROM registros
    """)

    mascotas = cursor.fetchall()

    conexion.close()

    return render_template(
        "mascotas.html",
        mascotas=mascotas
    )


# ELIMINAR
@app.route("/eliminar/<int:id>")
def eliminar(id):

    conexion = sqlite3.connect("mascotas.db")
    cursor = conexion.cursor()

    cursor.execute("""
    DELETE FROM registros
    WHERE id = ?
    """, (id,))

    conexion.commit()
    conexion.close()

    return redirect("/")


# EDITAR
@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):

    conexion = sqlite3.connect("mascotas.db")
    cursor = conexion.cursor()

    if request.method == "POST":

        nueva_especie = request.form["especie"]

        cursor.execute("""
        UPDATE registros
        SET especie = ?
        WHERE id = ?
        """, (nueva_especie, id))

        nuevo_nombre = request.form["nombre"]

        cursor.execute("""
        UPDATE registros
        SET nombre = ?
        WHERE id = ?
        """, (nuevo_nombre, id))

        conexion.commit()
        conexion.close()

        return redirect("/")

    cursor.execute("""
    SELECT * FROM registros
    WHERE id = ?
    """, (id,))

    mascota = cursor.fetchone()

    conexion.close()

    return render_template(
        "editar.html",
        mascota=mascota
    )



app.run(debug=True)


############################################################











    

