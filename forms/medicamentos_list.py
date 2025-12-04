import tkinter as tk
from tkinter import ttk, messagebox
from config.database import DatabaseConnection

class MedicamentosList:
    def __init__(self, parent):
        self.db = DatabaseConnection()
        self.db.connect()

        self.window = tk.Toplevel(parent)
        self.window.title("Lista de Medicamentos")
        self.window.geometry("900x600")
        self.window.configure(bg="#f0f4f8")

        header = tk.Frame(self.window, bg="#ffa500")
        header.pack(fill=tk.X)
        title = tk.Label(header, text="Medicamentos", font=("Segoe UI", 16, "bold"), bg="#ffa500", fg="#fff")
        title.pack(pady=10, padx=10)

        # Search
        search_frame = tk.Frame(self.window, bg="#f0f4f8")
        search_frame.pack(fill=tk.X, padx=10, pady=(6,0))
        tk.Label(search_frame, text="Buscar (nombre o principio activo):", bg="#f0f4f8").pack(side=tk.LEFT, padx=(0,6))
        self.search_entry = tk.Entry(search_frame, width=40)
        self.search_entry.pack(side=tk.LEFT, padx=6)
        tk.Button(search_frame, text="Buscar", command=self.on_search, bg="#ffa500", fg="#fff").pack(side=tk.LEFT, padx=6)
        tk.Button(search_frame, text="Limpiar", command=self.on_clear, bg="#666", fg="#fff").pack(side=tk.LEFT, padx=6)

        # Treeview
        self.tree = ttk.Treeview(self.window)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        btn_frame = tk.Frame(self.window, bg="#f0f4f8")
        btn_frame.pack(fill=tk.X, padx=10, pady=8)
        tk.Button(btn_frame, text="Refrescar", command=self.load_data, bg="#ffa500", fg="#fff").pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Cerrar", command=self.window.destroy, bg="#666", fg="#fff").pack(side=tk.RIGHT, padx=5)

        self.load_data()

    def load_data(self):
        try:
            query = "SELECT * FROM medicamento"
            result = self.db.execute_query(query)

            # limpiar
            for i in self.tree.get_children():
                self.tree.delete(i)
            self.tree['columns'] = ()
            self.tree['show'] = 'headings'

            if not result:
                messagebox.showinfo("Info", "No hay medicamentos para mostrar")
                return

            cols = list(result[0].keys())
            self.tree['columns'] = cols
            for c in cols:
                self.tree.heading(c, text=c)
                self.tree.column(c, width=140, anchor=tk.W)

            for row in result:
                values = [row.get(c) for c in cols]
                self.tree.insert('', tk.END, values=values)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar medicamentos: {str(e)}")

    def on_search(self):
        term = self.search_entry.get().strip()
        try:
            if not term:
                self.load_data()
                return
            q = "%" + term + "%"
            query = "SELECT * FROM medicamento WHERE nombre LIKE %s OR principio_activo LIKE %s"
            result = self.db.execute_query(query, (q, q))

            for i in self.tree.get_children():
                self.tree.delete(i)
            if not result:
                messagebox.showinfo("Info", "No se encontraron registros")
                return
            cols = list(result[0].keys())
            self.tree['columns'] = cols
            for c in cols:
                self.tree.heading(c, text=c)
                self.tree.column(c, width=140, anchor=tk.W)
            for row in result:
                values = [row.get(c) for c in cols]
                self.tree.insert('', tk.END, values=values)
        except Exception as e:
            messagebox.showerror("Error", f"Búsqueda falló: {str(e)}")

    def on_clear(self):
        self.search_entry.delete(0, tk.END)
        self.load_data()
