
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from Models.login_models import User
from Views.home_view import DashboardVentana
from Views.theme import apply_theme


class LoginVentana:
    def __init__(self, root):
        self.root = root
        apply_theme(root)
        root.title("StockDesk | Iniciar sesión")
        root.geometry("900x560")
        root.minsize(900, 560)
        root.resizable(False, False)
        icon_path = Path(__file__).resolve().parents[1] / "assets" / "app.png"
        self.icon = tk.PhotoImage(file=str(icon_path))
        root.iconphoto(True, self.icon)
        self._crear_interfaz()

    def _crear_interfaz(self):
        brand = tk.Frame(self.root, bg="#132544", width=350)
        brand.pack(side="left", fill="y")
        brand.pack_propagate(False)
        tk.Label(brand, image=self.icon, bg="#132544").pack(anchor="w", padx=36, pady=(48, 24))
        for text, font, color, pady in [
            ("STOCKDESK", ("Segoe UI", 12, "bold"), "#93c5fd", (0, 40)),
            ("Tu inventario.\nEn un solo lugar.", ("Segoe UI", 26, "bold"), "white", (0, 18)),
            ("Consulta productos, registra artículos\ny mantén tu stock organizado.", ("Segoe UI", 11), "#cbd5e1", (0, 50)),
            ("PYTHON + MYSQL  /  LAB 7.1", ("Segoe UI", 9), "#93c5fd", (0, 0)),
        ]:
            tk.Label(brand, text=text, font=font, fg=color, bg="#132544", justify="left").pack(anchor="w", padx=36, pady=pady)
        content = tk.Frame(self.root, bg="white", padx=48, pady=48)
        content.pack(side="left", fill="both", expand=True)
        tk.Label(content, text="Bienvenido de nuevo", bg="white", fg="#17243b", font=("Segoe UI", 23, "bold")).pack(anchor="w")
        tk.Label(content, text="Ingresa tus datos para acceder al sistema.", bg="white", fg="#64748b", font=("Segoe UI", 11)).pack(anchor="w", pady=(10, 26))
        tk.Label(content, text="Usuario", bg="white", fg="#334155", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(0, 8))
        self.entry_usuario = ttk.Entry(content)
        self.entry_usuario.pack(fill="x")
        tk.Label(content, text="Contraseña", bg="white", fg="#334155", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(20, 8))
        self.entry_pass = ttk.Entry(content, show="*")
        self.entry_pass.pack(fill="x")
        self.show_password = tk.BooleanVar(value=False)
        tk.Checkbutton(content, text="Mostrar contraseña", variable=self.show_password, bg="white", activebackground="white", fg="#64748b", command=self._toggle_password).pack(anchor="w", pady=12)
        ttk.Button(content, text="Iniciar sesión  →", command=self._validar_login).pack(fill="x", pady=(12, 22))
        tk.Label(content, text="Acceso al panel de administración", bg="white", fg="#64748b", font=("Segoe UI", 9)).pack()
        self.entry_usuario.focus_set()
        self.entry_usuario.bind("<Return>", lambda event: self.entry_pass.focus_set())
        self.entry_pass.bind("<Return>", lambda event: self._validar_login())

    def _toggle_password(self):
        self.entry_pass.configure(show="" if self.show_password.get() else "*")

    def _validar_login(self):
        username = self.entry_usuario.get().strip()
        password = self.entry_pass.get()
        if not username or not password:
            messagebox.showwarning("Campos incompletos", "Ingresa tu usuario y contraseña.", parent=self.root)
            return
        result = User(username, password).auth()
        if result is None:
            messagebox.showerror("Sin conexión", "No se pudo consultar MySQL. Inicia el servidor, revisa Controller/config.py e importa login_system_db.sql.", parent=self.root)
        elif result:
            self._abrir_dashboard(result[0].get("nombre", "Usuario"))
        else:
            messagebox.showerror("Acceso denegado", "Usuario o contraseña incorrectos.", parent=self.root)
            self.entry_pass.delete(0, tk.END)
            self.entry_pass.focus_set()

    def _abrir_dashboard(self, nombre_completo):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.dashboard = DashboardVentana(self.root, nombre_completo)
