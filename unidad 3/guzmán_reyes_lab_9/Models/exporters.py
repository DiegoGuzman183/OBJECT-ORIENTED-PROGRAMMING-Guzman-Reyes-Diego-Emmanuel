import csv
import json
from fpdf import FPDF


class Exportador:
    def exportar(self, productos, ruta):
        raise NotImplementedError("Cada formato debe implementar este método.")

    def limpiar(self, productos):
        # MySQL regresa el precio como Decimal, lo paso a float para poder exportarlo
        return [
            {
                "id_product": p["id_product"],
                "nombre": p["nombre"],
                "precio": float(p["precio"]),
                "stock": p["stock"]
            }
            for p in productos
        ]


class ExportadorCSV(Exportador):
    def exportar(self, productos, ruta):
        with open(ruta, "w", newline="", encoding="utf-8-sig") as archivo:
            escritor = csv.DictWriter(
                archivo, fieldnames=["id_product", "nombre", "precio", "stock"])
            escritor.writeheader()
            escritor.writerows(self.limpiar(productos))


class ExportadorTXT(Exportador):
    def exportar(self, productos, ruta):
        with open(ruta, "w", encoding="utf-8") as archivo:
            archivo.write("--- REPORTE DE PRODUCTOS ---\n")
            for p in self.limpiar(productos):
                archivo.write(
                    f'ID: {p["id_product"]} | Nombre: {p["nombre"]} | '
                    f'Precio: ${p["precio"]:.2f} | Stock: {p["stock"]}\n'
                )


class ExportadorJSON(Exportador):
    def exportar(self, productos, ruta):
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(self.limpiar(productos), archivo,
                      ensure_ascii=False, indent=4)


class ExportadorPDF(Exportador):
    def exportar(self, productos, ruta):
        pdf = FPDF()
        pdf.add_page()

        pdf.set_font("Helvetica", "B", 16)
        pdf.cell(0, 10, "Reporte de Inventario de Productos", align="C")
        pdf.ln(15)

        # Encabezados de la tabla
        pdf.set_font("Helvetica", "B", 10)
        for titulo, ancho in [("ID", 20), ("Nombre", 90), ("Precio", 35), ("Stock", 30)]:
            pdf.cell(ancho, 9, titulo, border=1)
        pdf.ln(9)

        # Filas
        pdf.set_font("Helvetica", size=9)
        for p in self.limpiar(productos):
            # el PDF básico solo acepta latin-1, por eso se reemplazan los caracteres raros
            nombre = p["nombre"].encode("latin-1", errors="replace").decode("latin-1")
            pdf.cell(20, 8, str(p["id_product"]), border=1)
            pdf.cell(90, 8, nombre, border=1)
            pdf.cell(35, 8, f'${p["precio"]:.2f}', border=1)
            pdf.cell(30, 8, str(p["stock"]), border=1)
            pdf.ln(8)

        pdf.output(ruta)
