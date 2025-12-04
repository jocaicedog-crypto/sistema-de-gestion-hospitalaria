import tkinter as tk
from tkinter import ttk, messagebox
from config.database import DatabaseConnection
from auth.permissions import has_role

class PersonalForm:
    def __init__(self, parent, on_save_callback):
        self.on_save_callback = on_save_callback
        self.db = DatabaseConnection()
        self.db.connect()
        
        # Crear ventana de formulario
        self.form_window = tk.Toplevel(parent)
        self.form_window.title("Agregar Personal")
        self.form_window.geometry("900x650")
        self.form_window.configure(bg="#f0f4f8")
        
        # Header
        header = tk.Frame(self.form_window, bg="#00b386")
        header.pack(fill=tk.X)
        
        title = tk.Label(
            header,
            text="Formulario de Personal",
            font=("Segoe UI", 18, "bold"),
            bg="#00b386",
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
            text="Guardar Personal",
            font=("Segoe UI", 12, "bold"),
            bg="#00b386",
            fg="#ffffff",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.save_personal,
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
    
    def get_specialties(self):
        """Obtener especialidades de la base de datos"""
        try:
            query = "SELECT nombre FROM especialidad"
            result = self.db.execute_query(query)
            if result:
                return [row.get('nombre') for row in result if row.get('nombre')]
        except Exception as e:
            import sys
            print(f"Error en get_specialties: {str(e)}", file=sys.stderr)
        return []
    
    def create_form_fields(self, parent):
        """Crear campos del formulario"""
        fields = [
            ("Nombre", "text"),
            ("Teléfono", "text"),
            ("Dirección", "text"),
            ("Ciudad", "text"),
            ("Contraseña", "text"),
            ("Usuario (login)", "text"),
            ("Rol", "combo", ["medico", "enfermera", "admin"]),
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
            fg="#00b386",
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
    
    def save_personal(self):
        """Guardar datos del personal en tabla personal"""
        # Verificar permisos: solo admin
        if not has_role(['admin']):
            messagebox.showerror("Acceso denegado", "Solo admin puede crear personal.")
            return
        
        try:
            nombre = self.form_data["Nombre"].get().strip()
            telefono = self.form_data["Teléfono"].get().strip()
            direccion = self.form_data["Dirección"].get().strip()
            ciudad = self.form_data["Ciudad"].get().strip()
            constrasena = self.form_data["Contraseña"].get().strip()
            username = self.form_data["Usuario (login)"].get().strip()
            rol = self.form_data["Rol"].get().strip()
            
            # Validar campos obligatorios
            if not all([nombre, telefono, direccion, ciudad, constrasena, username, rol]):
                messagebox.showerror("Error", "Por favor completa todos los campos obligatorios")
                return
            
            # Verificar que el usuario no existe
            check_query = "SELECT id FROM personal WHERE username = %s"
            check_result = self.db.execute_query(check_query, (username,))
            if check_result:
                messagebox.showerror("Error", f"El usuario '{username}' ya existe en personal")
                return
            
            # Usar bcrypt para hashear contraseña
            try:
                from lib.security import hash_password
                password_hash = hash_password(constrasena)
            except:
                password_hash = constrasena  # Fallback a plaintext si falla bcrypt
            
            # Insertar personal en tabla personal
            insert_query = """
            INSERT INTO personal (nombre, telefono, direccion, ciudad, constrasena, rol, username)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            
            params = (nombre, telefono, direccion, ciudad, password_hash, rol, username)
            
            if self.db.execute_insert(insert_query, params):
                messagebox.showinfo("Éxito", f"Personal '{nombre}' guardado correctamente")
                self.db.disconnect()
                self.form_window.destroy()
                self.on_save_callback()
            else:
                messagebox.showerror("Error", "No se pudo guardar el personal")
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar: {str(e)}")
