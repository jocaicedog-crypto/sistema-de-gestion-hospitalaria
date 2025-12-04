import tkinter as tk
from tkinter import ttk, messagebox
from config.database import DatabaseConnection
from auth.permissions import has_role

class CitaForm:
    def __init__(self, parent, on_save_callback):
        self.on_save_callback = on_save_callback
        self.db = DatabaseConnection()
        self.db.connect()
        
        self.form_window = tk.Toplevel(parent)
        self.form_window.title("Agendar Cita")
        self.form_window.geometry("900x600")
        self.form_window.configure(bg="#f0f4f8")
        
        header = tk.Frame(self.form_window, bg="#ff6b6b")
        header.pack(fill=tk.X)
        
        title = tk.Label(
            header,
            text="Formulario de Cita",
            font=("Segoe UI", 18, "bold"),
            bg="#ff6b6b",
            fg="#ffffff"
        )
        title.pack(pady=15)
        
        canvas = tk.Canvas(self.form_window, bg="#f0f4f8", highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.form_window, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#f0f4f8")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.create_form_fields(scrollable_frame)
        
        button_frame = tk.Frame(self.form_window, bg="#f0f4f8")
        button_frame.pack(fill=tk.X, padx=20, pady=15)
        
        save_btn = tk.Button(
            button_frame,
            text="Guardar Cita",
            font=("Segoe UI", 12, "bold"),
            bg="#ff6b6b",
            fg="#ffffff",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.save_cita,
            padx=30,
            pady=10
        )
        save_btn.pack(side=tk.LEFT, padx=5)
        
        cancel_btn = tk.Button(
            button_frame,
            text="Cancelar",
            font=("Segoe UI", 12, "bold"),
            bg="#666666",
            fg="#ffffff",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.form_window.destroy,
            padx=30,
            pady=10
        )
        cancel_btn.pack(side=tk.LEFT, padx=5)
    
    def create_form_fields(self, parent):
        """Crear campos para tabla CITA"""
        fields = [
            ("Paciente", "combo", self.get_patients()),
            ("Personal", "combo", self.get_personal()),
            ("Fecha y Hora", "text"),
            ("Motivo", "text"),
            ("Estado", "combo", ["programada", "asistió", "no asistió", "cancelada"]),
        ]
        
        self.form_data = {}
        
        for field in fields:
            self.create_field(parent, field[0], field[1], field[2] if len(field) > 2 else None)
    
    def get_patients(self):
        """Obtener lista de pacientes desde tabla usuario"""
        try:
            query = "SELECT nombre FROM usuario LIMIT 200"
            result = self.db.execute_query(query)
            if result is None:
                # Error en la consulta / conexión
                return []
            if len(result) == 0:
                return []
            return [row.get('nombre') for row in result if row.get('nombre')]
        except Exception as e:
            import sys
            print(f"Error en get_patients: {str(e)}", file=sys.stderr)
            return []
    
    def get_personal(self):
        """Obtener lista de personal desde tabla personal"""
        try:
            query = "SELECT nombre FROM personal LIMIT 200"
            result = self.db.execute_query(query)
            if result is None:
                return []
            if len(result) == 0:
                return []
            return [row.get('nombre') for row in result if row.get('nombre')]
        except Exception as e:
            import sys
            print(f"Error en get_personal: {str(e)}", file=sys.stderr)
            return []
    
    def create_field(self, parent, label, field_type, options=None):
        """Crear campo individual"""
        frame = tk.Frame(parent, bg="#f0f4f8")
        frame.pack(fill=tk.X, padx=20, pady=10)
        
        label_widget = tk.Label(
            frame,
            text=label,
            font=("Segoe UI", 11, "bold"),
            bg="#f0f4f8",
            fg="#ff6b6b",
            width=20,
            anchor=tk.W
        )
        label_widget.pack(side=tk.LEFT, padx=(0, 10))
        
        if field_type == "text":
            entry = tk.Entry(
                frame,
                font=("Segoe UI", 11),
                width=40,
                relief=tk.FLAT,
                bg="#ffffff",
                fg="#333333"
            )
            entry.pack(side=tk.LEFT, ipady=8, padx=5)
            self.form_data[label] = entry
            
        elif field_type == "combo":
            # Si no hay opciones, mostrar un placeholder "Seleccione..." y dejar combobox vacío
            combo_values = options if options and len(options) > 0 else ["Seleccione..."]
            combo = ttk.Combobox(
                frame,
                values=combo_values,
                font=("Segoe UI", 11),
                width=37,
                state="readonly"
            )
            combo.pack(side=tk.LEFT, ipady=8, padx=5)
            self.form_data[label] = combo
    
    def save_cita(self):
        """Guardar cita en BD"""
        # Verificar permisos: admin, medico, enfermero, paciente (todos pueden agendar)
        if not has_role(['admin', 'medico', 'enfermero', 'paciente']):
            messagebox.showerror("Acceso denegado", "No tiene permisos para agendar citas.")
            return
        
        try:
            paciente_nombre = self.form_data["Paciente"].get()
            personal_nombre = self.form_data["Personal"].get()
            fecha_hora = self.form_data["Fecha y Hora"].get()
            motivo = self.form_data["Motivo"].get().strip()
            estado = self.form_data["Estado"].get()
            
            if not all([paciente_nombre, personal_nombre, fecha_hora, motivo, estado]):
                messagebox.showerror("Error", "Por favor completa todos los campos")
                return
            
            # Obtener IDs de la base de datos
            paciente_id = None
            personal_id = None

            # Obtener paciente_id desde tabla usuario
            try:
                paciente_query = "SELECT id FROM usuario WHERE nombre = %s LIMIT 1"
                paciente_result = self.db.execute_query(paciente_query, (paciente_nombre,))
                if paciente_result:
                    paciente_id = paciente_result[0].get('id')
            except Exception:
                pass

            # Obtener personal_id desde tabla personal
            try:
                personal_query = "SELECT id FROM personal WHERE nombre = %s LIMIT 1"
                personal_result = self.db.execute_query(personal_query, (personal_nombre,))
                if personal_result:
                    personal_id = personal_result[0].get('id')
            except Exception:
                pass

            if not paciente_id:
                messagebox.showerror("Error", "No se encontró el paciente seleccionado")
                return
            if not personal_id:
                messagebox.showerror("Error", "No se encontró el personal seleccionado")
                return

            # Validar y normalizar fecha/hora (acepta DD-MM-YYYY HH:MM o YYYY-MM-DD HH:MM)
            try:
                from datetime import datetime
                if '-' in fecha_hora and fecha_hora.count('-') == 2 and fecha_hora.count(':') == 1:
                    try:
                        dt = datetime.strptime(fecha_hora, "%d-%m-%Y %H:%M")
                    except:
                        dt = datetime.strptime(fecha_hora, "%Y-%m-%d %H:%M")
                else:
                    dt = datetime.strptime(fecha_hora, "%Y-%m-%d %H:%M")
                fecha_sql = dt.strftime("%Y-%m-%d %H:%M:%S")
            except Exception:
                messagebox.showerror("Error", "Formato de fecha/hora inválido. Use 'YYYY-MM-DD HH:MM' o 'DD-MM-YYYY HH:MM'.")
                return

            # Verificar conflicto para el mismo personal
            conflict_query = "SELECT * FROM cita WHERE personal_id = %s AND fecha_hora = %s"
            conflict = self.db.execute_query(conflict_query, (personal_id, fecha_sql))
            if conflict:
                messagebox.showerror("Error", "El personal ya tiene una cita en la misma fecha y hora")
                return

            insert_query = """
            INSERT INTO cita (paciente_id, personal_id, fecha_hora, motivo, estado)
            VALUES (%s, %s, %s, %s, %s)
            """

            params = (paciente_id, personal_id, fecha_sql, motivo, estado)
            
            if self.db.execute_insert(insert_query, params):
                messagebox.showinfo("Éxito", "Cita agendada correctamente")
                self.db.disconnect()
                self.form_window.destroy()
                self.on_save_callback()
            else:
                messagebox.showerror("Error", "No se pudo agendar la cita")
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar: {str(e)}")
