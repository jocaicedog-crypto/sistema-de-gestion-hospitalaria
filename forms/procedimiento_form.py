import tkinter as tk
from tkinter import ttk, messagebox
from config.database import DatabaseConnection
from auth.permissions import has_role

class ProcedimientoForm:
    def __init__(self, parent, on_save_callback):
        self.on_save_callback = on_save_callback
        self.db = DatabaseConnection()
        self.db.connect()

        self.window = tk.Toplevel(parent)
        self.window.title("Registrar Procedimiento")
        self.window.geometry("900x700")
        self.window.configure(bg="#f0f4f8")

        header = tk.Frame(self.window, bg="#16a085")
        header.pack(fill=tk.X)
        title = tk.Label(header, text="Formulario de Procedimiento", font=("Segoe UI", 18, "bold"), bg="#16a085", fg="#fff")
        title.pack(pady=15)

        canvas = tk.Canvas(self.window, bg="#f0f4f8", highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.window, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#f0f4f8")
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.create_form_fields(scrollable_frame)

        button_frame = tk.Frame(self.window, bg="#f0f4f8")
        button_frame.pack(fill=tk.X, padx=20, pady=15)
        tk.Button(button_frame, text="Guardar Procedimiento", font=("Segoe UI", 12, "bold"), bg="#16a085", fg="#fff", relief=tk.FLAT, cursor="hand2", command=self.save_procedimiento, padx=30, pady=10).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Cancelar", font=("Segoe UI", 12, "bold"), bg="#666", fg="#fff", relief=tk.FLAT, cursor="hand2", command=self.window.destroy, padx=30, pady=10).pack(side=tk.LEFT, padx=5)

    def create_form_fields(self, parent):
        fields = [
            ("Atención", "combo", self.get_atenciones()),
            ("Tipo de Procedimiento", "combo", self.get_procedimiento_tipos()),
            ("Cantidad", "text"),
            ("Precio Unitario", "text"),
        ]
        self.form_data = {}
        for field in fields:
            self.create_field(parent, field[0], field[1], field[2] if len(field) > 2 else None)

    def create_field(self, parent, label, field_type, options=None):
        frame = tk.Frame(parent, bg="#f0f4f8")
        frame.pack(fill=tk.X, padx=20, pady=10)
        label_widget = tk.Label(frame, text=label, font=("Segoe UI", 11, "bold"), bg="#f0f4f8", fg="#16a085", width=20, anchor=tk.W)
        label_widget.pack(side=tk.LEFT, padx=(0, 10))
        
        if field_type == "text":
            entry = tk.Entry(frame, font=("Segoe UI", 11), width=40, relief=tk.FLAT, bg="#fff", fg="#333")
            entry.pack(side=tk.LEFT, ipady=8, padx=5)
            self.form_data[label] = entry
        elif field_type == "combo":
            combo_values = options if options and len(options) > 0 else ["Seleccione..."]
            combo = ttk.Combobox(frame, values=combo_values, font=("Segoe UI", 11), width=37, state="readonly")
            combo.pack(side=tk.LEFT, ipady=8, padx=5)
            self.form_data[label] = combo

    def get_patients(self):
        try:
            query = "SELECT nombre FROM usuario WHERE LOWER(rol) = 'paciente' LIMIT 200"
            result = self.db.execute_query(query)
            if result is None:
                return []
            if len(result) == 0:
                result2 = self.db.execute_query("SELECT nombre FROM usuario LIMIT 200")
                if result2 is None or len(result2) == 0:
                    return []
                return [r.get('nombre') for r in result2 if r.get('nombre')]
            return [r.get('nombre') for r in result if r.get('nombre')]
        except Exception as e:
            import sys
            print(f"Error en get_patients (procedimiento): {str(e)}", file=sys.stderr)
            return []

    def get_atenciones(self):
        try:
            query = "SELECT atencion_id FROM atencion ORDER BY atencion_id DESC"
            result = self.db.execute_query(query)
            if result and len(result) > 0:
                return [str(r.get('atencion_id')) for r in result if r.get('atencion_id')]
        except Exception as e:
            import sys
            print(f"Error en get_atenciones (procedimiento): {str(e)}", file=sys.stderr)
        return ["No disponible"]

    def get_procedimiento_tipos(self):
        try:
            query = "SELECT nombre FROM procedimiento"
            result = self.db.execute_query(query)
            if result and len(result) > 0:
                return [r.get('nombre') for r in result if r.get('nombre')]
        except Exception as e:
            import sys
            print(f"Error en get_procedimiento_tipos: {str(e)}", file=sys.stderr)
        return ["No disponible"]

    def save_procedimiento(self):
        # Verificar permisos: admin, medico, enfermero
        if not has_role(['admin', 'medico', 'enfermero']):
            messagebox.showerror("Acceso denegado", "Solo personal médico puede crear procedimientos.")
            return
        
        try:
            atencion_id_str = self.form_data["Atención"].get()
            tipo = self.form_data["Tipo de Procedimiento"].get()
            cantidad = self.form_data["Cantidad"].get().strip()
            precio = self.form_data["Precio Unitario"].get().strip()

            if not all([atencion_id_str, tipo, cantidad, precio]):
                messagebox.showerror("Error", "Completa todos los campos obligatorios")
                return

            try:
                atencion_id = int(atencion_id_str)
                cantidad_int = int(cantidad)
                precio_float = float(precio)
            except:
                messagebox.showerror("Error", "Atención, cantidad y precio deben ser números")
                return

            proc_q = "SELECT procedimiento_id FROM procedimiento WHERE nombre = %s"
            proc_r = self.db.execute_query(proc_q, (tipo,))

            if not proc_r:
                messagebox.showerror("Error", "Procedimiento no encontrado")
                return

            proc_id = proc_r[0]['procedimiento_id']

            insert_query = "INSERT INTO atencion_procedimiento (atencion_id, procedimiento_id, cantidad, precio_unitario) VALUES (%s, %s, %s, %s)"
            params = (atencion_id, proc_id, cantidad_int, precio_float)

            if self.db.execute_insert(insert_query, params):
                messagebox.showinfo("Éxito", "Procedimiento registrado correctamente")
                self.db.disconnect()
                self.window.destroy()
                self.on_save_callback()
            else:
                messagebox.showerror("Error", "No se pudo registrar el procedimiento")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar: {str(e)}")
