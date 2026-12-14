
import tkinter as tk
from tkinter import ttk, messagebox
from Models.products_models import Product


class DashboardVentana:
    def __init__(self, root, nombre_usuario):
        self.root = root
        self.model = Product()

        self.root.title("StockDesk | Inventario")
        self.root.geometry("1100x680")
        self.root.minsize(850, 550)
        self.root.resizable(True, True)
        self.root.configure(bg="#eef2f7")

        self.configurar_estilos()
        self.crear_interfaz(nombre_usuario)
        self.cargar_productos()

    def configurar_estilos(self):
        estilo = ttk.Style(self.root)
        estilo.theme_use("clam")

        estilo.configure(
            "TFrame",
            background="#eef2f7"
        )

        estilo.configure(
            "TLabel",
            background="#eef2f7",
            foreground="#17243b",
            font=("Segoe UI", 11)
        )

        estilo.configure(
            "TButton",
            background="#2563eb",
            foreground="white",
            font=("Segoe UI", 10, "bold"),
            padding=(15, 10),
            borderwidth=0
        )

        estilo.map(
            "TButton",
            background=[("active", "#1d4ed8")]
        )

        estilo.configure(
            "TEntry",
            padding=8,
            fieldbackground="white"
        )

        estilo.configure(
            "TNotebook",
            background="#eef2f7",
            borderwidth=0
        )

        estilo.configure(
            "TNotebook.Tab",
            padding=(20, 12),
            font=("Segoe UI", 10, "bold")
        )

        estilo.map(
            "TNotebook.Tab",
            background=[("selected", "white")],
            foreground=[("selected", "#2563eb")]
        )

        estilo.configure(
            "Treeview",
            font=("Segoe UI", 10),
            rowheight=36,
            background="white",
            fieldbackground="white",
            foreground="#17243b",
            borderwidth=0
        )

        estilo.configure(
            "Treeview.Heading",
            font=("Segoe UI", 10, "bold"),
            background="#e2e8f0",
            foreground="#17243b",
            padding=10
        )

        estilo.map(
            "Treeview",
            background=[("selected", "#dbeafe")],
            foreground=[("selected", "#17243b")]
        )

    def crear_interfaz(self, nombre_usuario):
        encabezado = tk.Frame(self.root, bg="#132544")
        encabezado.pack(fill="x")

        tk.Label(
            encabezado,
            text="STOCKDESK",
            font=("Segoe UI", 20, "bold"),
            bg="#132544",
            fg="white"
        ).pack(side="left", padx=25, pady=22)

        tk.Label(
            encabezado,
            text=f"Bienvenido/a, {nombre_usuario}",
            font=("Segoe UI", 11),
            bg="#132544",
            fg="#cbd5e1"
        ).pack(side="right", padx=25)

        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(
            fill="both",
            expand=True,
            padx=22,
            pady=22
        )

        self.inicio_frame = ttk.Frame(self.tabs, padding=25)
        self.products_frame = ttk.Frame(self.tabs, padding=18)

        self.tabs.add(self.inicio_frame, text="Inicio")
        self.tabs.add(
            self.products_frame,
            text="Inventario de productos"
        )

        self.crear_inicio()
        self.crear_inventario()

        self.tabs.select(self.products_frame)

    def crear_inicio(self):
        ttk.Label(
            self.inicio_frame,
            text="Control de inventario",
            font=("Segoe UI", 24, "bold")
        ).pack(anchor="w", pady=(15, 10))

        ttk.Label(
            self.inicio_frame,
            text="Consulta tus productos y registra nuevos artículos.",
            wraplength=650
        ).pack(anchor="w", pady=(0, 25))

        ttk.Button(
            self.inicio_frame,
            text="Abrir inventario",
            command=lambda: self.tabs.select(self.products_frame)
        ).pack(anchor="w", pady=10)

        ttk.Button(
            self.inicio_frame,
            text="Cerrar sesión",
            command=self.cerrar_sesion
        ).pack(anchor="w", pady=10)

    def crear_inventario(self):
        self.products_frame.columnconfigure(1, weight=1)
        self.products_frame.rowconfigure(0, weight=1)

        formulario = tk.LabelFrame(
            self.products_frame,
            text=" Registrar producto ",
            font=("Segoe UI", 12, "bold"),
            bg="#eef2f7",
            fg="#17243b",
            padx=18,
            pady=18,
            relief="solid",
            borderwidth=1
        )
        formulario.grid(
            row=0,
            column=0,
            sticky="ns",
            padx=(0, 20)
        )

        ttk.Label(formulario, text="Nombre:").pack(
            anchor="w", pady=(8, 6)
        )
        self.entry_nombre = ttk.Entry(formulario, width=25)
        self.entry_nombre.pack(fill="x")

        ttk.Label(formulario, text="Precio ($):").pack(
            anchor="w", pady=(20, 6)
        )
        self.entry_precio = ttk.Entry(formulario, width=25)
        self.entry_precio.pack(fill="x")

        ttk.Label(formulario, text="Stock:").pack(
            anchor="w", pady=(20, 6)
        )
        self.entry_stock = ttk.Entry(formulario, width=25)
        self.entry_stock.pack(fill="x")

        ttk.Button(
            formulario,
            text="Guardar producto",
            command=self.guardar_producto
        ).pack(fill="x", pady=(28, 10))

        ttk.Button(
            formulario,
            text="Limpiar campos",
            command=self.limpiar_campos
        ).pack(fill="x", pady=5)

        panel_tabla = ttk.Frame(self.products_frame)
        panel_tabla.grid(row=0, column=1, sticky="nsew")
        panel_tabla.columnconfigure(0, weight=1)
        panel_tabla.rowconfigure(1, weight=1)

        barra = ttk.Frame(panel_tabla)
        barra.grid(
            row=0, column=0, columnspan=2,
            sticky="ew", pady=(0, 12)
        )

        ttk.Label(
            barra,
            text="Productos registrados",
            font=("Segoe UI", 14, "bold")
        ).pack(side="left")

        ttk.Button(
            barra,
            text="Actualizar",
            command=self.cargar_productos
        ).pack(side="right")

        columnas = ("id", "nombre", "precio", "stock")

        self.tree = ttk.Treeview(
            panel_tabla,
            columns=columnas,
            show="headings",
            selectmode="browse"
        )

        self.tree.heading("id", text="ID")
        self.tree.heading("nombre", text="Nombre")
        self.tree.heading("precio", text="Precio ($)")
        self.tree.heading("stock", text="Stock")

        self.tree.column("id", width=55, minwidth=45, anchor="center")
        self.tree.column("nombre", width=250, minwidth=120)
        self.tree.column(
            "precio", width=120, minwidth=90, anchor="e"
        )
        self.tree.column(
            "stock", width=80, minwidth=60, anchor="center"
        )

        scrollbar = ttk.Scrollbar(
            panel_tabla,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.grid(row=1, column=0, sticky="nsew")
        scrollbar.grid(row=1, column=1, sticky="ns")

        self.tree.tag_configure("par", background="#f8fafc")
        self.tree.tag_configure("impar", background="white")

        self.lbl_estado = ttk.Label(panel_tabla, text="")
        self.lbl_estado.grid(
            row=2, column=0, sticky="w", pady=(12, 0)
        )

    def cargar_productos(self):
        productos = self.model.get_all_products()

        if productos is None:
            self.lbl_estado.config(
                text="No se pudo actualizar el inventario."
            )
            messagebox.showerror(
                "Error de conexión",
                "No se pudieron cargar los productos.\n\n"
                "Verifica que MySQL esté iniciado y que hayas "
                "ejecutado Models/products.sql.",
                parent=self.root
            )
            return

        for fila in self.tree.get_children():
            self.tree.delete(fila)

        for indice, producto in enumerate(productos):
            self.tree.insert(
                "",
                "end",
                values=(
                    producto["id_product"],
                    producto["name"],
                    f'{producto["price"]:.2f}',
                    producto["stock"]
                ),
                tags=("par" if indice % 2 == 0 else "impar",)
            )

        self.lbl_estado.config(
            text=f"Total: {len(productos)} productos"
        )

    def guardar_producto(self):
        nombre = self.entry_nombre.get().strip()
        precio = self.entry_precio.get().strip()
        stock = self.entry_stock.get().strip()

        if not nombre or not precio or not stock:
            messagebox.showwarning(
                "Campos incompletos",
                "Completa nombre, precio y stock.",
                parent=self.root
            )
            return

        try:
            resultado = self.model.add_product(
                nombre, precio, stock
            )
        except ValueError as error:
            messagebox.showwarning(
                "Datos inválidos",
                str(error),
                parent=self.root
            )
            return

        if resultado is None:
            messagebox.showerror(
                "Error al guardar",
                "No se guardó el producto. Revisa la conexión "
                "con MySQL y la tabla products.",
                parent=self.root
            )
            return

        self.limpiar_campos()
        self.cargar_productos()

        messagebox.showinfo(
            "Producto registrado",
            "El producto se guardó correctamente.",
            parent=self.root
        )

    def limpiar_campos(self):
        self.entry_nombre.delete(0, tk.END)
        self.entry_precio.delete(0, tk.END)
        self.entry_stock.delete(0, tk.END)
        self.entry_nombre.focus_set()

    def cerrar_sesion(self):
        from Views.login_view import LoginVentana

        for widget in self.root.winfo_children():
            widget.destroy()

        self.root.minsize(1, 1)
        self.login = LoginVentana(self.root)