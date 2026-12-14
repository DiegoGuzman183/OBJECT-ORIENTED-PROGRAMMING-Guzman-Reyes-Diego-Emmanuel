
import mysql.connector
from models.connection_db import Conexion
import hashlib
import hmac
import secrets   

class UserModel:

    def __init__(self):
        self.conexion_db = Conexion()

    def registrar_usuario(self, nombre, email, password):
        conexion = self.conexion_db.conectar()

        if conexion is None:
            return "error"

        cursor = None

        try:
            cursor = conexion.cursor()

            consulta = """
                INSERT INTO users (username, email, password)
                VALUES (%s, %s, %s)
            """

            cursor.execute(consulta, (nombre, email, self.hash_password(password)))
            conexion.commit()

            return "ok"

        except mysql.connector.IntegrityError:
            return "duplicado"

        except mysql.connector.Error as error:
            print("Error al registrar usuario:", error)
            return "error"

        finally:
            if cursor is not None:
                cursor.close()
            conexion.close()

    def validar_usuario(self, email, password):
        conexion = self.conexion_db.conectar()

        if conexion is None:
            return None

        cursor = None

        try:
            cursor = conexion.cursor()

            consulta = """
                SELECT id_user, username, password
                FROM users
                WHERE email = %s
            """

            cursor.execute(consulta, (email,))
            usuario = cursor.fetchone()

            if usuario and self.verificar_password(password, usuario[2]):
                return usuario[:2]
            return None

        except mysql.connector.Error as error:
            print("Error al validar usuario:", error)
            return None

        finally:
            if cursor is not None:
                cursor.close()
            conexion.close()

    @staticmethod
    def hash_password(password):
        salt = secrets.token_hex(16)
        digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 600000).hex()
        return f"pbkdf2_sha256$600000${salt}${digest}"

    @staticmethod
    def verificar_password(password, almacenada):
        try:
            algoritmo, iteraciones, salt, esperado = almacenada.split("$")
            if algoritmo != "pbkdf2_sha256" or int(iteraciones) != 600000:
                return False
            actual = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), int(iteraciones)).hex()
            return hmac.compare_digest(actual, esperado)
        except (ValueError, TypeError, AttributeError):
            return False

    def cerrar(self):
        # Cada operación cierra su propia conexión.
        # Se conserva este método para mantener la interfaz
        # del controlador sencilla.
        pass
