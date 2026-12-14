import mysql.connector
from Controller.config import DB_config


class BaseDatos:
    def consultar(self, query, params=()):
        """Hace un SELECT y regresa una lista de diccionarios (o None si falla)."""
        try:
            conexion = mysql.connector.connect(**DB_config)
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(query, params)
            resultado = cursor.fetchall()
            conexion.close()
            return resultado
        except mysql.connector.Error as e:
            print(f"Error en la consulta: {e}")
            return None

    def ejecutar(self, query, params=()):
        """Hace un INSERT/UPDATE/DELETE y regresa True o False."""
        try:
            conexion = mysql.connector.connect(**DB_config)
            cursor = conexion.cursor()
            cursor.execute(query, params)
            conexion.commit()
            conexion.close()
            return True
        except mysql.connector.Error as e:
            print(f"Error al guardar: {e}")
            return False
