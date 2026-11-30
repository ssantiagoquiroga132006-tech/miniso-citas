import mysql.connector
import os


def conectar():
    conexion = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=os.getenv("MYSQL_PASSWORD", ""),
        database="miniso_citas_db"
    )

    return conexion
