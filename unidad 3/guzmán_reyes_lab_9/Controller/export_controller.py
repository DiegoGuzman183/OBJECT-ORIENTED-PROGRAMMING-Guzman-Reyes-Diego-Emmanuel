from Models.products_models import Product
from Models.exporters import ExportadorCSV, ExportadorTXT, ExportadorJSON, ExportadorPDF


class ExportController:
    def __init__(self):
        self.exportadores = {
            "CSV": ExportadorCSV,
            "TXT": ExportadorTXT,
            "JSON": ExportadorJSON,
            "PDF": ExportadorPDF
        }

    def exportar(self, formato, ruta_archivo):
        productos = Product().get_all()

        if productos is None:
            raise ConnectionError("No se pudo consultar la base de datos.")
        if not productos:
            raise ValueError("No hay productos para exportar.")
        if formato not in self.exportadores:
            raise ValueError("Formato no válido.")

        exportador = self.exportadores[formato]()
        exportador.exportar(productos, ruta_archivo)
