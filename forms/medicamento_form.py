import tkinter as tk
from tkinter import ttk, messagebox
from config.database import DatabaseConnection
from auth.permissions import require_roles, has_role
from auth.session import get_current_user

class MedicamentoForm:
    def __init__(self, parent, on_save_callback):
        self.on_save_callback = on_save_callback
        self.db = DatabaseConnection()
        self.db.connect()
        
        self.form_window = tk.Toplevel(parent)
        self.form_window.title("Agregar Medicamento")
        self.form_window.geometry("900x600")
        self.form_window.configure(bg="#f0f4f8")
        
        header = tk.Frame(self.form_window, bg="#ffa500")
        header.pack(fill=tk.X)
        
        title = tk.Label(
            header,
            text="Formulario de Medicamento",
            font=("Segoe UI", 18, "bold"),
            bg="#ffa500",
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
            text="Guardar Medicamento",
            font=("Segoe UI", 12, "bold"),
            bg="#ffa500",
            fg="#ffffff",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.save_medicamento,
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
        """Crear campos para tabla MEDICAMENTO"""
        fields = [
            ("Nombre", "text"),
            ("Principio Activo", "text"),
            ("Presentación", "text"),
            ("Precio Unitario", "text"),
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
            fg="#ffa500",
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
    
    def save_medicamento(self):
        """Guardar medicamento en BD (solo admin y enfermero)"""
        # Verificar permisos
        if not has_role(['admin', 'enfermero', 'medico']):
            messagebox.showerror("Acceso denegado", "Solo admin, médico o enfermero puede crear medicamentos.")
            return
        
        try:
            nombre = self.form_data["Nombre"].get().strip()
            principio_activo = self.form_data["Principio Activo"].get().strip()
            presentacion = self.form_data["Presentación"].get().strip()
            precio = self.form_data["Precio Unitario"].get().strip()
            
            if not all([nombre, principio_activo, presentacion, precio]):
                messagebox.showerror("Error", "Por favor completa todos los campos")
                return
            
            try:
                precio_float = float(precio)
            except:
                messagebox.showerror("Error", "El precio debe ser un número")
                return
            
            insert_query = """
            INSERT INTO medicamento (nombre, principio_activo, presentacion, precio_unitario)
            VALUES (%s, %s, %s, %s)
            """
            
            params = (nombre, principio_activo, presentacion, precio_float)
            
            if self.db.execute_insert(insert_query, params):
                messagebox.showinfo("Éxito", "Medicamento guardado correctamente")
                self.db.disconnect()
                self.form_window.destroy()
                self.on_save_callback()
            else:
                messagebox.showerror("Error", "No se pudo guardar el medicamento")
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar: {str(e)}")
