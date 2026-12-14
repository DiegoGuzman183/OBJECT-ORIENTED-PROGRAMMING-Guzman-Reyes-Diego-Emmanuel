
from decimal import Decimal, InvalidOperation
from Controller.connection_db import Database_connection


class Product:
    """Model for reading and registering inventory products."""
    def __init__(self):
        self.db_connection = Database_connection()

    @staticmethod
    def validate(name, price, stock):
        name = str(name).strip()
        if not name or len(name) > 100:
            raise ValueError("El nombre debe tener entre 1 y 100 caracteres.")
        try:
            price = Decimal(str(price))
        except InvalidOperation:
            raise ValueError("Ingresa un precio numérico, por ejemplo 350.00.") from None
        if not price.is_finite() or price < 0 or price > Decimal("99999999.99"):
            raise ValueError("El precio debe estar entre 0 y 99999999.99.")
        if price != price.quantize(Decimal("0.01")):
            raise ValueError("El precio admite como máximo dos decimales.")
        stock_text = str(stock).strip()
        if not stock_text.isascii() or not stock_text.isdigit():
            raise ValueError("El stock debe ser un número entero no negativo.")
        stock = int(stock_text)
        if stock > 2147483647:
            raise ValueError("El stock es demasiado grande.")
        return name, price, stock

    def get_all_products(self):
        return self.db_connection.ejecutar_consulta(
            "SELECT id_product, name, price, stock FROM products ORDER BY id_product")

    def add_product(self, name, price, stock):
        values = self.validate(name, price, stock)
        return self.db_connection.ejecutar_cambio(
            "INSERT INTO products (name, price, stock) VALUES (%s, %s, %s)", values)
