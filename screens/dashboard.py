import tkinter as tk
from tkinter import ttk, messagebox
from forms.patient_form import PatientForm
from forms.personal_form import PersonalForm
from forms.cita_form import CitaForm
from forms.medicamento_form import MedicamentoForm
from forms.patients_list import PatientsList
from forms.personal_list import PersonalList
from forms.agenda_form import AgendaForm
from forms.medicamentos_list import MedicamentosList
from forms.atencion_form import AtencionForm
from forms.atencion_list import AtencionList
from forms.prescripcion_form import PrescripcionForm
from forms.prescripcion_list import PrescripcionList
from forms.diagnostico_list import DiagnosticoList
from forms.procedimiento_form import ProcedimientoForm
from forms.procedimiento_list import ProcedimientoList
from forms.factura_form import FacturaForm
from forms.factura_list import FacturaList
from forms.pago_form import PagoForm
from forms.pago_list import PagoList
from auth.session import get_current_user
from auth.permissions import has_role

class DashboardScreen:
    def __init__(self, parent, on_logout):
        self.parent = parent
        self.on_logout = on_logout

        self.parent.configure(bg="#f0f4f8")

        # Header
        header = tk.Frame(parent, bg="#0066cc", height=80)
        header.pack(fill=tk.X)

        header_title = tk.Label(
            header,
            text="Sistema de Gestion Hospitalaria",
            font=("Segoe UI", 24, "bold"),
            bg="#0066cc",
            fg="#ffffff"
        )
        header_title.pack(side=tk.LEFT, padx=30, pady=20)
        
        # Mostrar usuario actual y rol
        user = get_current_user()
        user_info = ""
        if user:
            user_info = f"Usuario: {user.get('nombre', 'N/A')} ({user.get('rol', 'N/A')})"
        
        user_label = tk.Label(
            header,
            text=user_info,
            font=("Segoe UI", 11),
            bg="#0066cc",
            fg="#e0e0e0"
        )
        user_label.pack(side=tk.LEFT, padx=20)

        logout_btn = tk.Button(
            header,
            text="Cerrar Sesion",
            font=("Segoe UI", 11, "bold"),
            bg="#ff6b6b",
            fg="#ffffff",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.logout,
            padx=15,
            pady=8
        )
        logout_btn.pack(side=tk.RIGHT, padx=30, pady=20)

        # Main content
        main_content = tk.Frame(parent, bg="#f0f4f8")
        main_content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Welcome title
        welcome = tk.Label(
            main_content,
            text="Bienvenido al Sistema Hospitalario",
            font=("Segoe UI", 18, "bold"),
            bg="#f0f4f8",
            fg="#0066cc"
        )
        welcome.pack(pady=20, anchor=tk.W)

        # Options grid (scrollable)
        canvas = tk.Canvas(main_content, bg="#f0f4f8", highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_content, orient="vertical", command=canvas.yview)
        options_frame = tk.Frame(canvas, bg="#f0f4f8")

        options_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=options_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill=tk.BOTH, expand=True)
        scrollbar.pack(side="right", fill="y")

        # Define dashboard cards (2-column grid) - filtradas por rol
        # Obtener rol del usuario
        user = get_current_user()
        user_role = user.get('rol', 'paciente') if user else 'paciente'
        
        # Todas las tarjetas disponibles con restricción de rol
        all_cards = [
            # Opciones para todos (pacientes, médicos, staff)
            ("VER MEDICAMENTOS", "Visualizar inventario de medicamentos disponibles", "#f39c12", lambda: MedicamentosList(parent), ['admin', 'medico', 'enfermero', 'paciente']),
            ("CITAS", "Agendar citas médicas", "#ff6b6b", lambda: CitaForm(parent, self.refresh_dashboard), ['admin', 'medico', 'enfermero', 'paciente']),
            ("VER ATENCIONES", "Ver tu historial médico y atenciones", "#8e44ad", lambda: AtencionList(parent), ['admin', 'medico', 'enfermero', 'paciente']),
            ("VER PRESCRIPCIONES", "Ver prescripciones y plan de tratamiento", "#c0392b", lambda: PrescripcionList(parent), ['admin', 'medico', 'enfermero', 'paciente']),
            ("VER DIAGNOSTICOS", "Ver diagnósticos médicos", "#3498db", lambda: DiagnosticoList(parent), ['admin', 'medico', 'enfermero', 'paciente']),
            ("VER PROCEDIMIENTOS", "Ver procedimientos realizados", "#117a65", lambda: ProcedimientoList(parent), ['admin', 'medico', 'enfermero', 'paciente']),
            ("VER FACTURAS", "Ver y gestionar facturas", "#d68910", lambda: FacturaList(parent), ['admin', 'medico', 'enfermero', 'paciente']),
            ("VER PAGOS", "Ver historial de pagos", "#1e8449", lambda: PagoList(parent), ['admin', 'medico', 'enfermero', 'paciente']),
            
            # Opciones para staff administrativo
            ("VER PACIENTES", "Visualizar todos los pacientes del sistema", "#1f8ef1", lambda: PatientsList(parent), ['admin', 'medico', 'enfermero']),
            
            # Gestión de pacientes (solo admin y médico)
            ("PACIENTES", "Registrar nuevos pacientes", "#0066cc", lambda: PatientForm(parent, self.refresh_dashboard), ['admin', 'medico']),
            
            # Gestión administrativa (solo admin)
            ("PERSONAL", "Gestionar personal médico y administrativo", "#00b386", lambda: PersonalForm(parent, self.refresh_dashboard), ['admin']),
            ("VER PERSONAL", "Visualizar todo el personal", "#20c997", lambda: PersonalList(parent), ['admin', 'medico', 'enfermero']),
            ("AGENDA PERSONAL", "Ver y agendar turnos del personal", "#ff6b6b", lambda: AgendaForm(parent, self.refresh_dashboard), ['admin', 'medico', 'enfermero']),
            
            # Módulos médicos (personal de salud)
            ("MEDICAMENTOS", "Crear/Editar inventario de medicamentos", "#ffa500", lambda: MedicamentoForm(parent, self.refresh_dashboard), ['admin', 'enfermero', 'medico']),
            ("ATENCIONES", "Registrar atenciones médicas", "#9b59b6", lambda: AtencionForm(parent, self.refresh_dashboard), ['admin', 'medico', 'enfermero']),
            ("PRESCRIPCIONES", "Prescribir medicamentos a pacientes", "#e74c3c", lambda: PrescripcionForm(parent, self.refresh_dashboard), ['admin', 'medico', 'enfermero']),
            ("PROCEDIMIENTOS", "Registrar procedimientos médicos", "#16a085", lambda: ProcedimientoForm(parent, self.refresh_dashboard), ['admin', 'medico', 'enfermero']),
            
            # Facturación (solo enfermero y admin crean; paciente solo ve/paga)
            ("FACTURAS", "Generar y gestionar facturas", "#f39c12", lambda: FacturaForm(parent, self.refresh_dashboard), ['admin', 'enfermero']),
            ("PAGOS", "Registrar pagos", "#27ae60", lambda: PagoForm(parent, self.refresh_dashboard), ['admin', 'enfermero', 'paciente']),
        ]
        
        # Filtrar tarjetas según rol del usuario
        cards = [card for card in all_cards if user_role in card[4]]
        
        # Make 2 columns expandable
        options_frame.columnconfigure(0, weight=1)
        options_frame.columnconfigure(1, weight=1)

        for idx, (title, desc, color, cb, _) in enumerate(cards):
            row = idx // 2
            col = idx % 2
            card = self.create_option_card(options_frame, title, desc, color, cb)
            if card:
                card.grid(row=row, column=col, padx=12, pady=12, sticky='nsew')

    def create_option_card(self, parent, title, description, color, callback):
        """Create an option card"""
        card = tk.Frame(parent, bg="#ffffff", relief=tk.RAISED, bd=1)
        card.configure(padx=0, pady=0)

        card.bind("<Enter>", lambda e: card.configure(bg="#f5f5f5"))
        card.bind("<Leave>", lambda e: card.configure(bg="#ffffff"))

        title_label = tk.Label(
            card,
            text=title,
            font=("Segoe UI", 16, "bold"),
            bg="#ffffff",
            fg=color
        )
        title_label.pack(anchor=tk.W, padx=20, pady=(10, 5))

        desc_label = tk.Label(
            card,
            text=description,
            font=("Segoe UI", 11),
            bg="#ffffff",
            fg="#666666"
        )
        desc_label.pack(anchor=tk.W, padx=20, pady=(5, 10))

        if callback:
            button = tk.Button(
                card,
                text="Ir ",
                font=("Segoe UI", 11, "bold"),
                bg=color,
                fg="#ffffff",
                relief=tk.FLAT,
                cursor="hand2",
                command=callback,
                padx=30,
                pady=8
            )
            button.pack(anchor=tk.E, padx=20, pady=10)
        return card

    def logout(self):
        """Logout"""
        if messagebox.askyesno("Confirm", "Desea cerrar sesion?"):
            from auth.session import clear_current_user
            clear_current_user()
            self.on_logout()

    def refresh_dashboard(self):
        """Refresh dashboard"""
        messagebox.showinfo("Exito", "Datos guardados correctamente")
