
from tkinter import ttk


def apply_theme(root):
    root.configure(bg="#eef2f7")
    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure(".", font=("Segoe UI", 10), background="#eef2f7", foreground="#17243b")
    style.configure("TButton", padding=(16, 10), background="#2563eb", foreground="white", borderwidth=0)
    style.map("TButton", background=[("active", "#1d4ed8"), ("disabled", "#94a3b8")])
    style.configure("TEntry", padding=9, fieldbackground="white")
    style.configure("TNotebook", borderwidth=0)
    style.configure("TNotebook.Tab", padding=(22, 12), background="#e2e8f0")
    style.map("TNotebook.Tab", background=[("selected", "white")], foreground=[("selected", "#2563eb")])
    style.configure("Treeview", rowheight=38, fieldbackground="white", background="white", borderwidth=0)
    style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#e2e8f0", padding=12)
    style.map("Treeview", background=[("selected", "#dbeafe")], foreground=[("selected", "#17243b")])
    style.configure("TLabelframe", bordercolor="#cbd5e1")
    style.configure("TLabelframe.Label", font=("Segoe UI", 11, "bold"))
