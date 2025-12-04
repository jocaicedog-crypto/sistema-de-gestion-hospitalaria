import tkinter as tk
from tkinter import messagebox
import re
from config.database import DatabaseConnection
from auth.session import set_current_user, clear_current_user
from lib.security import check_password
from lib.logger import logger


class LoginScreen:
    def __init__(self, parent, on_login_success):
        self.parent = parent
        self.on_login_success = on_login_success
        self.db = DatabaseConnection()
        self.db.connect()

        self.parent.configure(bg="#0066cc")

        # Frame principal
        main_frame = tk.Frame(parent, bg="#0066cc")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Panel izquierdo (Logo)
        left_panel = tk.Frame(main_frame, bg="#004a99", width=400)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        title_label = tk.Label(
            left_panel,
            text="🏥\nSISTEMA HOSPITALARIO",
            font=("Segoe UI", 32, "bold"),
            bg="#004a99",
            fg="#ffffff",
        )
        title_label.pack(pady=100)

        subtitle = tk.Label(
            left_panel,
            text="Gestión moderna de pacientes\ny personal médico",
            font=("Segoe UI", 14),
            bg="#004a99",
            fg="#e0e0e0",
        )
        subtitle.pack()

        # Panel derecho (Formulario)
        right_panel = tk.Frame(main_frame, bg="#ffffff")
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Título del formulario
        form_title = tk.Label(
            right_panel,
            text="Iniciar Sesión",
            font=("Segoe UI", 28, "bold"),
            bg="#ffffff",
            fg="#0066cc",
        )
        form_title.pack(pady=40)

        # Campo Usuario
        user_label = tk.Label(
            right_panel,
            text="Usuario",
            font=("Segoe UI", 12, "bold"),
            bg="#ffffff",
            fg="#333333",
        )
        user_label.pack(pady=(20, 5), padx=40, anchor=tk.W)

        self.user_entry = tk.Entry(
            right_panel,
            font=("Segoe UI", 12),
            width=30,
            relief=tk.FLAT,
            bg="#f0f4f8",
            fg="#333333",
        )
        self.user_entry.pack(pady=(0, 20), padx=40, ipady=10)

        # Campo Contraseña
        pass_label = tk.Label(
            right_panel,
            text="Contraseña",
            font=("Segoe UI", 12, "bold"),
            bg="#ffffff",
            fg="#333333",
        )
        pass_label.pack(pady=(20, 5), padx=40, anchor=tk.W)

        self.pass_entry = tk.Entry(
            right_panel,
            font=("Segoe UI", 12),
            width=30,
            show="●",
            relief=tk.FLAT,
            bg="#f0f4f8",
            fg="#333333",
        )
        self.pass_entry.pack(pady=(0, 30), padx=40, ipady=10)

        # Botón de Login
        login_btn = tk.Button(
            right_panel,
            text="ACCEDER",
            font=("Segoe UI", 14, "bold"),
            bg="#0066cc",
            fg="#ffffff",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.validate_login,
            padx=50,
            pady=12,
        )
        login_btn.pack(pady=20)

        # Info de demo
        demo_info = tk.Label(
            right_panel,
            text="Demo: usuario: admin | contraseña: admin123",
            font=("Segoe UI", 10),
            bg="#ffffff",
            fg="#666666",
        )
        demo_info.pack(pady=20)

    def validate_login(self):
        """Validar credenciales contra tabla USUARIOS en BD"""
        username = self.user_entry.get().strip()
        password = self.pass_entry.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Complete todos los campos")
            return

        try:
            # Consultar usuario por nombre o username (obtener todos los campos; soporta variantes de columna)
            query = "SELECT * FROM usuarios WHERE nombre = %s OR username = %s LIMIT 1"
            result = self.db.execute_query(query, (username, username))

            if not result:
                messagebox.showerror("Error", "Credenciales inválidas")
                self.pass_entry.delete(0, tk.END)
                return

            user_row = result[0]
            stored = user_row.get('contraseña') or user_row.get('contrasena')
            if stored is None:
                messagebox.showerror("Error", "Credenciales inválidas (usuario sin contraseña)")
                return

            # Verificar contraseña (soporta bcrypt y plaintext legacy)
            if not check_password(stored, password):
                messagebox.showerror("Error", "Credenciales inválidas")
                self.pass_entry.delete(0, tk.END)
                return

            # Login exitoso
            self.user_id = user_row.get('id')
            # Column for role may be 'rol' or 'tipo' depending on schema
            user_tipo = user_row.get('rol') or user_row.get('tipo') or user_row.get('rol_id') or 'paciente'
            user_nombre = user_row.get('nombre', username)

            set_current_user({
                'id': self.user_id,
                'nombre': user_nombre,
                'rol': user_tipo,
            })

            messagebox.showinfo("Éxito", f"Bienvenido {user_nombre} ({user_tipo})")
            self.db.disconnect()
            self.on_login_success()
        except Exception as e:
            logger.exception(f"Error en validate_login: {e}")
            messagebox.showerror("Error de conexión", f"No se pudo conectar a la BD: {str(e)}")
