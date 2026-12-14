from Controller.conection_db import BaseDatos


class Product:
    def __init__(self, nombre="", precio=0, stock=0):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def get_all(self):
        query = "SELECT id_product, nombre, precio, stock FROM products ORDER BY id_product"
        return BaseDatos().consultar(query)

    def save(self):
        query = "INSERT INTO products (nombre, precio, stock) VALUES (%s, %s, %s)"
        return BaseDatos().ejecutar(query, (self.nombre, self.precio, self.stock))
