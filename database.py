import mysql.connector

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password=""
)

cursor = conexion.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS usuarios_db")

conexion.database = "usuarios_db"

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios(
id INT AUTO_INCREMENT PRIMARY KEY,
usuario VARCHAR(50),
password VARCHAR(50)
)
""")

cursor.execute("INSERT INTO usuarios(usuario,password) VALUES('admin','1234')")
cursor.execute("INSERT INTO usuarios(usuario,password) VALUES('usuario','abcd')")

conexion.commit()
conexion.close()

print("Base de datos creada")
