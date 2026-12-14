import tkinter as tk
from tkinter import messagebox
from Models.login_models import User
from Views.home_view import DashboardVentana


class LoginVentana:
    def __init__(self, root):
        self.root = root
        self.root.title("Inicio de sesión")
        self.root.geometry("380x400")
        self.root.resizable(False, False)
        self.root.configure(bg="#EDF5F0")

        tk.Label(root, text="Bienvenido", font=("Arial", 22, "bold"),
                 bg="#EDF5F0", fg="#245C45").pack(pady=(30, 25))

        tk.Label(root, text="Usuario:", bg="#EDF5F0").pack(anchor="w", padx=40)
        self.entry_usuario = tk.Entry(root, font=("Arial", 12))
        self.entry_usuario.pack(fill="x", padx=40, pady=(5, 15))

        tk.Label(root, text="Contraseña:", bg="#EDF5F0").pack(anchor="w", padx=40)
        self.entry_pass = tk.Entry(root, font=("Arial", 12), show="*")
        self.entry_pass.pack(fill="x", padx=40, pady=(5, 25))

        tk.Button(root, text="Iniciar sesión", bg="#378562", fg="white",
                  pady=8, command=self.validar_login).pack(fill="x", padx=40)

        self.entry_usuario.focus_set()

    def validar_login(self):
        usuario = self.entry_usuario.get().strip()
        password = self.entry_pass.get()

        if not usuario or not password:
            messagebox.showwarning("Campos vacíos", "Escribe tu usuario y contraseña.")
            return

        datos = User(usuario, password).auth()

        if datos is None:
            messagebox.showerror("Error", "No se pudo conectar a la base de datos.")
        elif datos:
            for widget in self.root.winfo_children():
                widget.destroy()
            DashboardVentana(self.root, datos[0]["nombre"])
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos.")
