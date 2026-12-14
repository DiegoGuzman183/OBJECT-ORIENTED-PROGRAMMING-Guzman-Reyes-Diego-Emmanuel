
"""Conexión MySQL utilizada por el modelo."""
import os
import mysql.connector


class Conexion:
    def __init__(self):
        self.host = os.getenv("DB_HOST", "localhost")
        self.usuario = os.getenv("DB_USER", "root")
        self.password = os.getenv("DB_PASSWORD", "")
        self.base_datos = os.getenv("DB_NAME", "login_mvc")

    def conectar(self):
        try:
            return mysql.connector.connect(
                host=self.host, user=self.usuario, password=self.password,
                database=self.base_datos, connection_timeout=5
            )
        except mysql.connector.Error as error:
            print("Error al conectar con MySQL:", error)
            return None

    def probar(self):
        conexion = self.conectar()
        if conexion is None:
            return False
        cursor = None
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT id_user, username, email, password FROM users LIMIT 0")
            cursor.fetchall()
            return True
        except mysql.connector.Error as error:
            print("Error al comprobar la tabla users:", error)
            return False
        finally:
            if cursor is not None:
                cursor.close()
            conexion.close()
