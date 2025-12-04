import tkinter as tk
from tkinter import ttk, messagebox
from config.database import DatabaseConnection
from auth.permissions import has_role

class PrescripcionForm:
    def __init__(self, parent, on_save_callback):
        self.on_save_callback = on_save_callback
        self.db = DatabaseConnection()
        self.db.connect()

        self.window = tk.Toplevel(parent)
        self.window.title("Crear Prescripción")
        self.window.geometry("900x700")
        self.window.configure(bg="#f0f4f8")

        header = tk.Frame(self.window, bg="#e74c3c")
        header.pack(fill=tk.X)
        title = tk.Label(header, text="Formulario de Prescripción", font=("Segoe UI", 18, "bold"), bg="#e74c3c", fg="#fff")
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
        tk.Button(button_frame, text="Guardar Prescripción", font=("Segoe UI", 12, "bold"), bg="#e74c3c", fg="#fff", relief=tk.FLAT, cursor="hand2", command=self.save_prescripcion, padx=30, pady=10).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Cancelar", font=("Segoe UI", 12, "bold"), bg="#666", fg="#fff", relief=tk.FLAT, cursor="hand2", command=self.window.destroy, padx=30, pady=10).pack(side=tk.LEFT, padx=5)

    def create_form_fields(self, parent):
        fields = [
            ("Atención", "combo", self.get_atenciones()),
            ("Medicamento", "combo", self.get_medicamentos()),
            ("Dosis", "text"),
            ("Frecuencia", "combo", ["Cada 4 horas", "Cada 6 horas", "Cada 8 horas", "Cada 12 horas", "Una vez al día", "Dos veces al día", "Tres veces al día"]),
            ("Duración (días)", "text"),
        ]
        self.form_data = {}
        for field in fields:
            self.create_field(parent, field[0], field[1], field[2] if len(field) > 2 else None)

    def create_field(self, parent, label, field_type, options=None):
        frame = tk.Frame(parent, bg="#f0f4f8")
        frame.pack(fill=tk.X, padx=20, pady=10)
        label_widget = tk.Label(frame, text=label, font=("Segoe UI", 11, "bold"), bg="#f0f4f8", fg="#e74c3c", width=20, anchor=tk.W)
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
            print(f"Error en get_patients (prescripcion): {str(e)}", file=sys.stderr)
            return []

    def get_atenciones(self):
        try:
            query = "SELECT atencion_id FROM atencion ORDER BY atencion_id DESC"
            result = self.db.execute_query(query)
            if result and len(result) > 0:
                return [str(r.get('atencion_id')) for r in result if r.get('atencion_id')]
        except Exception as e:
            import sys
            print(f"Error en get_atenciones: {str(e)}", file=sys.stderr)
        return ["No disponible"]

    def get_medicamentos(self):
        try:
            query = "SELECT nombre FROM medicamento ORDER BY nombre LIMIT 50"
            result = self.db.execute_query(query)
            if result and len(result) > 0:
                return [r.get('nombre') for r in result if r.get('nombre')]
        except Exception as e:
            import sys
            print(f"Error en get_medicamentos: {str(e)}", file=sys.stderr)
        return ["No disponible"]

    def save_prescripcion(self):
        # Verificar permisos: admin, medico, enfermero
        if not has_role(['admin', 'medico', 'enfermero']):
            messagebox.showerror("Acceso denegado", "Solo personal médico puede crear prescripciones.")
            return
        
        try:
            atencion_id_str = self.form_data["Atención"].get()
            medicamento_nombre = self.form_data["Medicamento"].get()
            dosis = self.form_data["Dosis"].get().strip()
            frecuencia = self.form_data["Frecuencia"].get()
            duracion = self.form_data["Duración (días)"].get().strip()

            if not all([atencion_id_str, medicamento_nombre, dosis, frecuencia, duracion]):
                messagebox.showerror("Error", "Completa todos los campos obligatorios")
                return

            try:
                atencion_id = int(atencion_id_str)
                duracion_int = int(duracion)
            except:
                messagebox.showerror("Error", "Atención y duración deben ser números")
                return

            med_q = "SELECT med_id FROM medicamento WHERE nombre = %s"
            med_r = self.db.execute_query(med_q, (medicamento_nombre,))

            if not med_r:
                messagebox.showerror("Error", "Medicamento no encontrado")
                return

            med_id = med_r[0]['med_id']

            insert_query = "INSERT INTO prescripcion (atencion_id, med_id, dosis, frecuencia, dias) VALUES (%s, %s, %s, %s, %s)"
            params = (atencion_id, med_id, dosis, frecuencia, duracion_int)

            if self.db.execute_insert(insert_query, params):
                messagebox.showinfo("Éxito", "Prescripción registrada correctamente")
                self.db.disconnect()
                self.window.destroy()
                self.on_save_callback()
            else:
                messagebox.showerror("Error", "No se pudo registrar la prescripción")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar: {str(e)}")
