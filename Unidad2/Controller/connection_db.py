
import mysql.connector
from mysql.connector import Error
from Controller.config import DB_config


class Database_connection:
    def __init__(self):
        self.config = DB_config

    def get_connection(self):
        return mysql.connector.connect(**self.config)

    def _execute(self, query, params=(), write=False):
        connection = None
        cursor = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query, params)
            if write:
                connection.commit()
                return cursor.lastrowid
            return cursor.fetchall()
        except Error as error:
            if connection and write:
                connection.rollback()
            print(f"Error de MySQL: {error}")
            return None
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def ejecutar_consulta(self, query, params=()):
        return self._execute(query, params)

    def ejecutar_cambio(self, query, params=()):
        return self._execute(query, params, write=True)
