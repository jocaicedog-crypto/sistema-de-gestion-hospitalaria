import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from config.database import DatabaseConnection
from auth.permissions import has_role

class PatientForm:
    def __init__(self, parent, on_save_callback):
        self.on_save_callback = on_save_callback
        self.db = DatabaseConnection()
        self.db.connect()
        
        # Crear ventana de formulario
        self.form_window = tk.Toplevel(parent)
        self.form_window.title("Agregar Paciente")
        self.form_window.geometry("900x700")
        self.form_window.configure(bg="#f0f4f8")
        
        # Header
        header = tk.Frame(self.form_window, bg="#0066cc")
        header.pack(fill=tk.X)
        
        title = tk.Label(
            header,
            text="Formulario de Paciente",
            font=("Segoe UI", 18, "bold"),
            bg="#0066cc",
            fg="#ffffff"
        )
        title.pack(pady=15)
        
        # Contenedor scrollable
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
        
        # Campos del formulario
        self.create_form_fields(scrollable_frame)
        
        # Botones
        button_frame = tk.Frame(self.form_window, bg="#f0f4f8")
        button_frame.pack(fill=tk.X, padx=20, pady=15)
        
        save_btn = tk.Button(
            button_frame,
            text="Guardar Paciente",
            font=("Segoe UI", 12, "bold"),
            bg="#00b386",
            fg="#ffffff",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.save_patient,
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
        """Crear campos del formulario"""
        fields = [
            ("Nombre Completo", "text"),
            ("Teléfono", "text"),
            ("Dirección", "text"),
            ("Ciudad", "text"),
            ("Contraseña", "text"),
            ("Usuario (login)", "text"),
        ]
        
        self.form_data = {}
        
        for field in fields:
            self.create_field(parent, field[0], field[1], field[2] if len(field) > 2 else None)
    
    def create_field(self, parent, label, field_type, options=None):
        """Crear campo individual"""
        frame = tk.Frame(parent, bg="#f0f4f8")
        frame.pack(fill=tk.X, padx=20, pady=10)
        
        label_widget = tk.Label(
            frame,
            text=label,
            font=("Segoe UI", 11, "bold"),
            bg="#f0f4f8",
            fg="#0066cc",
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
            combo = ttk.Combobox(
                frame,
                values=options,
                font=("Segoe UI", 11),
                width=37,
                state="readonly"
            )
            combo.pack(side=tk.LEFT, ipady=8, padx=5)
            self.form_data[label] = combo
            
        elif field_type == "date":
            entry = tk.Entry(
                frame,
                font=("Segoe UI", 11),
                width=40,
                relief=tk.FLAT,
                bg="#ffffff",
                fg="#999999"
            )
            entry.insert(0, "DD-MM-YYYY")
            entry.pack(side=tk.LEFT, ipady=8, padx=5)
            self.form_data[label] = entry
    
    def get_eps_list(self):
        """Obtener lista de EPS de la BD"""
        try:
            query = "SELECT nombre FROM eps"
            result = self.db.execute_query(query)
            if result:
                return [row.get('nombre') for row in result if row.get('nombre')]
        except Exception as e:
            import sys
            print(f"Error en get_eps_list: {str(e)}", file=sys.stderr)
        return ["No disponible"]
    
    def save_patient(self):
        """Guardar datos del paciente en tabla usuario con rol='paciente'"""
        # Verificar permisos: solo admin
        if not has_role(['admin']):
            messagebox.showerror("Acceso denegado", "Solo admin puede crear pacientes.")
            return
        
        try:
            nombre = self.form_data["Nombre Completo"].get().strip()
            telefono = self.form_data["Teléfono"].get().strip()
            direccion = self.form_data["Dirección"].get().strip()
            ciudad = self.form_data["Ciudad"].get().strip()
            constrasena = self.form_data["Contraseña"].get().strip()
            username = self.form_data["Usuario (login)"].get().strip()
            
            if not all([nombre, telefono, direccion, ciudad, constrasena, username]):
                messagebox.showerror("Error", "Por favor completa todos los campos obligatorios")
                return
            
            # Verificar que el usuario no existe
            check_query = "SELECT id FROM usuario WHERE username = %s"
            check_result = self.db.execute_query(check_query, (username,))
            if check_result:
                messagebox.showerror("Error", f"El usuario '{username}' ya existe")
                return
            
            # Insertar en tabla usuario con rol='paciente'
            insert_query = """
            INSERT INTO usuario (nombre, telefono, direccion, ciudad, constrasena, rol, username)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            
            # Usar bcrypt para hashear contraseña
            try:
                from lib.security import hash_password
                password_hash = hash_password(constrasena)
            except:
                password_hash = constrasena  # Fallback a plaintext si falla bcrypt
            
            params = (nombre, telefono, direccion, ciudad, password_hash, 'paciente', username)
            
            if self.db.execute_insert(insert_query, params):
                messagebox.showinfo("Éxito", f"Paciente '{nombre}' guardado correctamente con usuario '{username}'")
                self.db.disconnect()
                self.form_window.destroy()
                self.on_save_callback()
            else:
                messagebox.showerror("Error", "No se pudo guardar el paciente")
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar: {str(e)}")
