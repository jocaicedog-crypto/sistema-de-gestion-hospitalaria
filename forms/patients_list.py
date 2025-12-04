import tkinter as tk
from tkinter import ttk, messagebox
from config.database import DatabaseConnection

class PatientsList:
    def __init__(self, parent):
        self.db = DatabaseConnection()
        self.db.connect()

        self.window = tk.Toplevel(parent)
        self.window.title("Lista de Pacientes")
        self.window.geometry("1000x600")
        self.window.configure(bg="#f0f4f8")

        header = tk.Frame(self.window, bg="#0066cc")
        header.pack(fill=tk.X)
        title = tk.Label(header, text="Pacientes", font=("Segoe UI", 16, "bold"), bg="#0066cc", fg="#fff")
        title.pack(pady=10, padx=10)

        # Barra de búsqueda
        search_frame = tk.Frame(self.window, bg="#f0f4f8")
        search_frame.pack(fill=tk.X, padx=10, pady=(6, 0))
        tk.Label(search_frame, text="Buscar (nombre o documento):", bg="#f0f4f8").pack(side=tk.LEFT, padx=(0,6))
        self.search_entry = tk.Entry(search_frame, width=40)
        self.search_entry.pack(side=tk.LEFT, padx=6)
        search_btn = tk.Button(search_frame, text="Buscar", command=self.on_search, bg="#0066cc", fg="#fff")
        search_btn.pack(side=tk.LEFT, padx=6)
        clear_btn = tk.Button(search_frame, text="Limpiar", command=self.on_clear, bg="#666", fg="#fff")
        clear_btn.pack(side=tk.LEFT, padx=6)

        # Treeview
        self.tree = ttk.Treeview(self.window)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Control buttons
        btn_frame = tk.Frame(self.window, bg="#f0f4f8")
        btn_frame.pack(fill=tk.X, padx=10, pady=8)

        refresh_btn = tk.Button(btn_frame, text="Refrescar", command=self.load_data, bg="#0066cc", fg="#fff")
        refresh_btn.pack(side=tk.LEFT, padx=5)

        close_btn = tk.Button(btn_frame, text="Cerrar", command=self.window.destroy, bg="#666", fg="#fff")
        close_btn.pack(side=tk.RIGHT, padx=5)

        self.load_data()

    def load_data(self):
        try:
            query = "SELECT * FROM usuario"
            result = self.db.execute_query(query)

            # Limpiar tree
            for col in self.tree.get_children():
                self.tree.delete(col)
            self.tree['columns'] = ()
            self.tree['show'] = 'headings'

            if result is None:
                # Mostrar error más detallado si está disponible
                db_err = None
                try:
                    db_err = self.db.last_error
                except Exception:
                    db_err = None
                msg = "No se pudo cargar la lista de pacientes (error de conexión). Revisa la configuración de la base de datos."
                if db_err:
                    msg += f"\n\nDetalles: {db_err}"
                messagebox.showerror("Error", msg)
                return
            if len(result) == 0:
                messagebox.showinfo("Info", "No hay pacientes para mostrar")
                return

            # Configurar columnas dinámicamente según las claves del diccionario
            cols = list(result[0].keys())
            self.tree['columns'] = cols

            for c in cols:
                self.tree.heading(c, text=c)
                self.tree.column(c, width=100, anchor=tk.W)

            for row in result:
                values = [row.get(c) for c in cols]
                self.tree.insert('', tk.END, values=values)

        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar la lista de pacientes: {str(e)}")

    def on_search(self):
        term = self.search_entry.get().strip()
        try:
            if not term:
                self.load_data()
                return
            q = "%" + term + "%"
            query = "SELECT * FROM usuario WHERE nombre LIKE %s OR username LIKE %s"
            result = self.db.execute_query(query, (q, q))

            # refrescar tree
            for col in self.tree.get_children():
                self.tree.delete(col)
            if not result:
                messagebox.showinfo("Info", "No se encontraron registros")
                return
            cols = list(result[0].keys())
            self.tree['columns'] = cols
            for c in cols:
                self.tree.heading(c, text=c)
                self.tree.column(c, width=100, anchor=tk.W)
            for row in result:
                values = [row.get(c) for c in cols]
                self.tree.insert('', tk.END, values=values)
        except Exception as e:
            messagebox.showerror("Error", f"Búsqueda falló: {str(e)}")

    def on_clear(self):
        self.search_entry.delete(0, tk.END)
        self.load_data()

