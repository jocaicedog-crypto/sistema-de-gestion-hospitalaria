import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from config.database import DatabaseConnection
from auth.permissions import has_role

class AtencionForm:
    def __init__(self, parent, on_save_callback):
        self.on_save_callback = on_save_callback
        self.db = DatabaseConnection()
        self.db.connect()

        self.window = tk.Toplevel(parent)
        self.window.title("Registrar Atención Médica")
        self.window.geometry("900x700")
        self.window.configure(bg="#f0f4f8")

        header = tk.Frame(self.window, bg="#9b59b6")
        header.pack(fill=tk.X)
        title = tk.Label(header, text="Formulario de Atención Médica", font=("Segoe UI", 18, "bold"), bg="#9b59b6", fg="#fff")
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
        tk.Button(button_frame, text="Guardar Atención", font=("Segoe UI", 12, "bold"), bg="#9b59b6", fg="#fff", relief=tk.FLAT, cursor="hand2", command=self.save_atencion, padx=30, pady=10).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Cancelar", font=("Segoe UI", 12, "bold"), bg="#666", fg="#fff", relief=tk.FLAT, cursor="hand2", command=self.window.destroy, padx=30, pady=10).pack(side=tk.LEFT, padx=5)

    def create_form_fields(self, parent):
        fields = [
            ("Paciente", "combo", self.get_patients()),
            ("Personal (Médico)", "combo", self.get_personal()),
            ("Fecha y Hora", "text"),
            ("Diagnóstico", "text"),
            ("Notas/Observaciones", "text"),
            ("Estado", "combo", ["en proceso", "completada", "cancelada"]),
        ]
        self.form_data = {}
        for field in fields:
            self.create_field(parent, field[0], field[1], field[2] if len(field) > 2 else None)

    def create_field(self, parent, label, field_type, options=None):
        frame = tk.Frame(parent, bg="#f0f4f8")
        frame.pack(fill=tk.X, padx=20, pady=10)
        label_widget = tk.Label(frame, text=label, font=("Segoe UI", 11, "bold"), bg="#f0f4f8", fg="#9b59b6", width=20, anchor=tk.W)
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
                # fallback a todos los usuarios
                query2 = "SELECT nombre FROM usuario LIMIT 200"
                result2 = self.db.execute_query(query2)
                if result2 is None or len(result2) == 0:
                    return []
                return [r.get('nombre') for r in result2 if r.get('nombre')]
            return [r.get('nombre') for r in result if r.get('nombre')]
        except Exception as e:
            import sys
            print(f"Error en get_patients (atencion): {str(e)}", file=sys.stderr)
            return []

    def get_personal(self):
        try:
            query = "SELECT nombre FROM personal LIMIT 200"
            result = self.db.execute_query(query)
            if result is None or len(result) == 0:
                return []
            return [r.get('nombre') for r in result if r.get('nombre')]
        except Exception as e:
            import sys
            print(f"Error en get_personal (atencion): {str(e)}", file=sys.stderr)
            return []

    def save_atencion(self):
        # Verificar permisos: admin, medico, enfermero
        if not has_role(['admin', 'medico', 'enfermero']):
            messagebox.showerror("Acceso denegado", "Solo personal médico puede crear atenciones.")
            return
        
        try:
            paciente_nombre = self.form_data["Paciente"].get()
            personal_nombre = self.form_data["Personal (Médico)"].get()
            fecha_hora = self.form_data["Fecha y Hora"].get().strip()
            diagnostico = self.form_data["Diagnóstico"].get().strip()
            notas = self.form_data["Notas/Observaciones"].get().strip()
            estado = self.form_data["Estado"].get()

            if not all([paciente_nombre, personal_nombre, fecha_hora, diagnostico, estado]):
                messagebox.showerror("Error", "Completa todos los campos obligatorios")
                return

            # Validar fecha
            try:
                dt = datetime.strptime(fecha_hora, "%Y-%m-%d %H:%M")
                fecha_sql = dt.strftime("%Y-%m-%d %H:%M:%S")
            except:
                messagebox.showerror("Error", "Formato de fecha/hora inválido (YYYY-MM-DD HH:MM)")
                return

            paciente_q = "SELECT id FROM usuario WHERE nombre = %s LIMIT 1"
            personal_q = "SELECT id FROM personal WHERE nombre = %s LIMIT 1"
            paciente_r = self.db.execute_query(paciente_q, (paciente_nombre,))
            personal_r = self.db.execute_query(personal_q, (personal_nombre,))

            if not paciente_r or not personal_r:
                messagebox.showerror("Error", "Paciente o personal no encontrado")
                return

            paciente_id = paciente_r[0]['id']
            personal_id = personal_r[0]['id']

            insert_query = "INSERT INTO atencion (paciente_id, personal_id, fecha_hora, motivo, resumen, estado) VALUES (%s, %s, %s, %s, %s, %s)"
            params = (paciente_id, personal_id, fecha_sql, diagnostico, notas, estado)

            if self.db.execute_insert(insert_query, params):
                messagebox.showinfo("Éxito", "Atención registrada correctamente")
                self.db.disconnect()
                self.window.destroy()
                self.on_save_callback()
            else:
                messagebox.showerror("Error", "No se pudo registrar la atención")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar: {str(e)}")
