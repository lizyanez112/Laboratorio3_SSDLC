from flask import Flask, request

import mysql.connector

app = Flask(__name__)

@app.route('/')
def login():

    return '''
    <h2>Login SSDLC</h2>

    <form method="POST" action="/ingresar">

        Usuario:
        <input type="text" name="usuario"><br><br>

        Password:
        <input type="password" name="password"><br><br>

        <input type="submit" value="Ingresar">

    </form>
    '''

@app.route('/ingresar', methods=['POST'])
def ingresar():

    usuario = request.form['usuario']
    password = request.form['password']

    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="usuarios_db"
    )

    cursor = conexion.cursor()

    consulta = "SELECT * FROM usuarios WHERE usuario=%s AND password=%s"

    cursor.execute(consulta, (usuario, password))

    resultado = cursor.fetchone()

    conexion.close()

    if resultado:
        return "<h1>✅ Acceso concedido</h1>"
    else:
        return "<h1>❌ Acceso denegado</h1>"

app.run(debug=True)
