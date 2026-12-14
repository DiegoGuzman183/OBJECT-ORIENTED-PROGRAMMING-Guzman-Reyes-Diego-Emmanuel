import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from Models.products_models import Product
from Controller.export_controller import ExportController


class DashboardVentana:
    def __init__(self, root, nombre_usuario):
        self.root = root
        self.root.title("Panel principal - Inventario")
        self.root.geometry("950x550")
        self.root.resizable(True, True)
        self.root.configure(bg="#EDF5F0")

        # Encabezado
        encabezado = tk.Frame(root, bg="#EDF5F0")
        encabezado.pack(fill="x", padx=20, pady=15)

        tk.Label(encabezado, text=f"Bienvenido/a, {nombre_usuario}",
                 font=("Arial", 16, "bold"), bg="#EDF5F0",
                 fg="#245C45").pack(side="left")

        tk.Button(encabezado, text="Cerrar sesión", bg="#378562", fg="white",
                  command=self.cerrar_sesion).pack(side="right")

        # Pestañas
        pestanas = ttk.Notebook(root)
        pestanas.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        inicio = tk.Frame(pestanas, bg="white")
        inventario = tk.Frame(pestanas, bg="#EDF5F0")
        pestanas.add(inicio, text="Inicio")
        pestanas.add(inventario, text="Inventario de productos")

        tk.Label(inicio, text="Sistema de inventario",
                 font=("Arial", 22, "bold"), bg="white",
                 fg="#245C45").pack(pady=(60, 15))

        # Formulario (lado izquierdo)
        formulario = tk.LabelFrame(inventario, text="Registrar producto",
                                   bg="#EDF5F0", padx=15, pady=15)
        formulario.pack(side="left", fill="y", padx=15, pady=15)

        self.entry_nombre = self.crear_campo(formulario, "Nombre:")
        self.entry_precio = self.crear_campo(formulario, "Precio ($):")
        self.entry_stock = self.crear_campo(formulario, "Stock:")

        tk.Button(formulario, text="Guardar producto", bg="#378562", fg="white",
                  pady=8, command=self.guardar_producto).pack(fill="x", pady=15)

        # Tabla y botones de exportar (lado derecho)
        listado = tk.Frame(inventario, bg="#EDF5F0")
        listado.pack(side="left", fill="both", expand=True, padx=(0, 15), pady=15)

        botones = tk.Frame(listado, bg="#EDF5F0")
        botones.pack(fill="x", pady=(0, 10))

        ttk.Button(botones, text="Actualizar tabla",
                   command=self.cargar_productos).pack(side="left", padx=5)

        for formato in ["CSV", "TXT", "JSON", "PDF"]:
            ttk.Button(botones, text=f"Exportar a {formato}",
                       command=lambda f=formato: self.exportar(f)).pack(side="left", padx=5)

        self.tabla = ttk.Treeview(listado, show="headings",
                                  columns=("id", "nombre", "precio", "stock"))
        for columna, titulo, ancho in [("id", "ID", 50), ("nombre", "Nombre", 220),
                                       ("precio", "Precio ($)", 100), ("stock", "Stock", 70)]:
            self.tabla.heading(columna, text=titulo)
            self.tabla.column(columna, width=ancho, anchor="center")
        self.tabla.pack(fill="both", expand=True)

        self.cargar_productos()

    def crear_campo(self, padre, texto):
        tk.Label(padre, text=texto, bg="#EDF5F0").pack(anchor="w")
        entrada = tk.Entry(padre, font=("Arial", 11), width=20)
        entrada.pack(fill="x", pady=(5, 15))
        return entrada

    def cargar_productos(self):
        productos = Product().get_all()

        if productos is None:
            messagebox.showerror("Error", "No se pudieron cargar los productos.")
            return

        # Borrar lo anterior para no repetir filas
        self.tabla.delete(*self.tabla.get_children())

        for p in productos:
            self.tabla.insert("", "end", values=(
                p["id_product"], p["nombre"], f'{p["precio"]:.2f}', p["stock"]))

    def guardar_producto(self):
        nombre = self.entry_nombre.get().strip()

        if not nombre or len(nombre) > 100:
            messagebox.showwarning("Nombre incorrecto",
                                   "Escribe un nombre de 1 a 100 caracteres.")
            return

        try:
            precio = float(self.entry_precio.get().strip())
            stock = int(self.entry_stock.get().strip())
            if precio < 0 or stock < 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Datos incorrectos",
                                   "El precio y el stock deben ser números positivos.\n"
                                   "El stock debe ser entero.")
            return

        if Product(nombre, precio, stock).save():
            messagebox.showinfo("Guardado", "Producto registrado correctamente.")
            self.entry_nombre.delete(0, tk.END)
            self.entry_precio.delete(0, tk.END)
            self.entry_stock.delete(0, tk.END)
            self.cargar_productos()
        else:
            messagebox.showerror("Error", "No se pudo guardar el producto.")

    def exportar(self, formato):
        extension = formato.lower()

        ruta = filedialog.asksaveasfilename(
            title=f"Guardar archivo {formato}",
            defaultextension=f".{extension}",
            initialfile=f"productos.{extension}",
            filetypes=[(f"Archivo {formato}", f"*.{extension}")]
        )

        if not ruta:
            return

        try:
            ExportController().exportar(formato, ruta)
            messagebox.showinfo("Listo", f"Se exportaron los productos a {formato}.")
        except Exception as error:
            messagebox.showerror("Error", str(error))

    def cerrar_sesion(self):
        from Views.login_view import LoginVentana

        for widget in self.root.winfo_children():
            widget.destroy()
        LoginVentana(self.root)
