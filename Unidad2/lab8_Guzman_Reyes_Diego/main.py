
"""Punto de entrada del Lab 08."""
import argparse
import tkinter as tk
from tkinter import messagebox
from controllers.auth_controller import Authentication
from models.connection_db import Conexion
from models.user_model import UserModel
from views.login_view import LoginView


def main():
    parser = argparse.ArgumentParser(description="Lab 08: registro y acceso MVC")
    parser.add_argument("--test-db", action="store_true", help="Comprobar MySQL y la tabla users sin abrir ventanas")
    args = parser.parse_args()
    if args.test_db:
        correcto = Conexion().probar()
        print("Conexión y tabla users correctas." if correcto else "No se pudo comprobar la base de datos.")
        return 0 if correcto else 1

    root = tk.Tk()
    root.withdraw()
    if not Conexion().probar():
        messagebox.showerror("MySQL", "No se pudo conectar o falta la tabla users. Ejecuta models/schema.sql y revisa la configuración.", parent=root)
        root.destroy()
        return 1
    modelo = UserModel()
    vista = LoginView(root)
    controlador = Authentication(modelo, vista)
    root.deiconify()
    root.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
