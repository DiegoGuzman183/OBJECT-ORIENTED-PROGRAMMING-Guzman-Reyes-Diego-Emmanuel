
from Controller.connection_db import Database_connection
class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.db_connection = Database_connection()

    def auth(self):
        query = "SELECT * FROM users WHERE username = %s AND password = %s"
        params = (self.username, self.password)
        result = self.db_connection.ejecutar_consulta(query, params)
        return result