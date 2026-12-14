from Controller.conection_db import BaseDatos


class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def auth(self):
        query = """
            SELECT id_user, username, nombre
            FROM users
            WHERE username = %s AND password = %s
        """
        return BaseDatos().consultar(query, (self.username, self.password))
