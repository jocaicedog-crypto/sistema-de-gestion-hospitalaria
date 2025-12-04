import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from config.database import DatabaseConnection

class AgendaForm:
    def __init__(self, parent, on_save_callback=None):
        self.on_save_callback = on_save_callback
        self.db = DatabaseConnection()
        self.db.connect()

        self.window = tk.Toplevel(parent)
        self.window.title("Agenda del Personal")
        self.window.geometry("1000x650")
        self.window.configure(bg="#f0f4f8")

        header = tk.Frame(self.window, bg="#ff6b6b")
        header.pack(fill=tk.X)
        title = tk.Label(header, text="Agenda del Personal", font=("Segoe UI", 16, "bold"), bg="#ff6b6b", fg="#fff")
        title.pack(pady=10, padx=10)

        control_frame = tk.Frame(self.window, bg="#f0f4f8")
        control_frame.pack(fill=tk.X, padx=10, pady=6)

        tk.Label(control_frame, text="Personal:", font=("Segoe UI", 11, "bold"), bg="#f0f4f8").pack(side=tk.LEFT, padx=(0,6))
        self.personal_combo = ttk.Combobox(control_frame, values=self.get_personal(), state='readonly', width=40)
        self.personal_combo.pack(side=tk.LEFT, padx=6)

        view_btn = tk.Button(control_frame, text="Ver Agenda", bg="#ff6b6b", fg="#fff", command=self.load_agenda)
        view_btn.pack(side=tk.LEFT, padx=6)

        # Treeview para mostrar citas
        self.tree = ttk.Treeview(self.window)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.tree['show'] = 'headings'

        # Panel para crear nueva cita
        form_frame = tk.Frame(self.window, bg="#f0f4f8")
        form_frame.pack(fill=tk.X, padx=10, pady=6)

        tk.Label(form_frame, text="Paciente (opcional):", bg="#f0f4f8").grid(row=0, column=0, sticky='w')
        self.paciente_combo = ttk.Combobox(form_frame, values=self.get_patients(), state='readonly', width=30)
        self.paciente_combo.grid(row=0, column=1, padx=6, pady=4)

        tk.Label(form_frame, text="Fecha y Hora (YYYY-MM-DD HH:MM):", bg="#f0f4f8").grid(row=1, column=0, sticky='w')
        self.fecha_entry = tk.Entry(form_frame, width=35)
        self.fecha_entry.grid(row=1, column=1, padx=6, pady=4)

        tk.Label(form_frame, text="Motivo:", bg="#f0f4f8").grid(row=2, column=0, sticky='w')
        self.motivo_entry = tk.Entry(form_frame, width=60)
        self.motivo_entry.grid(row=2, column=1, padx=6, pady=4)

        tk.Label(form_frame, text="Estado:", bg="#f0f4f8").grid(row=3, column=0, sticky='w')
        self.estado_combo = ttk.Combobox(form_frame, values=["programada", "asistió", "no asistió", "cancelada"], state='readonly')
        self.estado_combo.grid(row=3, column=1, padx=6, pady=4)
        self.estado_combo.set("programada")

        save_btn = tk.Button(form_frame, text="Agregar a Agenda", bg="#00b386", fg="#fff", command=self.add_agenda_item)
        save_btn.grid(row=4, column=1, pady=8, sticky='w')

        close_btn = tk.Button(form_frame, text="Cerrar", bg="#666", fg="#fff", command=self.window.destroy)
        close_btn.grid(row=4, column=1, pady=8, sticky='e')

    def get_personal(self):
        try:
            query = "SELECT CONCAT(nombres, ' ', apellidos) as nombre FROM personal"
            result = self.db.execute_query(query)
            return [r['nombre'] for r in result] if result else []
        except Exception:
            return []

    def get_patients(self):
        try:
            query = "SELECT CONCAT(nombres, ' ', apellidos) as nombre FROM pacientes"
            result = self.db.execute_query(query)
            return [r['nombre'] for r in result] if result else []
        except Exception:
            return []

    def get_id_for_personal(self, fullname):
        query = "SELECT personal_id FROM personal WHERE CONCAT(nombres, ' ', apellidos) = %s"
        result = self.db.execute_query(query, (fullname,))
        if not result:
            return None
        row = result[0]
        return row.get('personal_id')

    def get_id_for_paciente(self, fullname):
        if not fullname:
            return None
        query = "SELECT paciente_id FROM pacientes WHERE CONCAT(nombres, ' ', apellidos) = %s"
        result = self.db.execute_query(query, (fullname,))
        if not result:
            return None
        row = result[0]
        return row.get('paciente_id')

    def load_agenda(self):
        personal_nombre = self.personal_combo.get()
        if not personal_nombre:
            messagebox.showerror("Error", "Selecciona un personal")
            return
        personal_id = self.get_id_for_personal(personal_nombre)
        if not personal_id:
            messagebox.showerror("Error", "No se encontró el personal en la base de datos")
            return

        query = "SELECT * FROM cita WHERE personal_id = %s ORDER BY fecha_hora"
        result = self.db.execute_query(query, (personal_id,))

        # Limpiar tree
        for col in self.tree.get_children():
            self.tree.delete(col)
        self.tree['columns'] = ()

        if not result:
            messagebox.showinfo("Info", "No hay citas para este personal")
            return

        cols = list(result[0].keys())
        self.tree['columns'] = cols
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=140, anchor=tk.W)

        for row in result:
            values = [row.get(c) for c in cols]
            self.tree.insert('', tk.END, values=values)

    def add_agenda_item(self):
        personal_nombre = self.personal_combo.get()
        paciente_nombre = self.paciente_combo.get()
        fecha_hora = self.fecha_entry.get().strip()
        motivo = self.motivo_entry.get().strip()
        estado = self.estado_combo.get().strip()

        if not personal_nombre or not fecha_hora or not motivo or not estado:
            messagebox.showerror("Error", "Completa todos los campos obligatorios")
            return

        # Validar formato de fecha/hora
        try:
            # Aceptar DD-MM-YYYY HH:MM o YYYY-MM-DD HH:MM
            if '-' in fecha_hora and fecha_hora.count('-') == 2 and fecha_hora.count(':') == 1:
                # detectar formato DD-MM-YYYY HH:MM
                try:
                    dt = datetime.strptime(fecha_hora, "%d-%m-%Y %H:%M")
                except:
                    dt = datetime.strptime(fecha_hora, "%Y-%m-%d %H:%M")
            else:
                dt = datetime.strptime(fecha_hora, "%Y-%m-%d %H:%M")
            fecha_sql = dt.strftime("%Y-%m-%d %H:%M:%S")
        except Exception:
            messagebox.showerror("Error", "Formato de fecha/hora inválido. Use 'YYYY-MM-DD HH:MM' o 'DD-MM-YYYY HH:MM'")
            return

        personal_id = self.get_id_for_personal(personal_nombre)
        paciente_id = self.get_id_for_paciente(paciente_nombre)

        if not personal_id:
            messagebox.showerror("Error", "No se encontró el personal seleccionado")
            return

        # Verificar conflictos: misma fecha_hora para el mismo personal
        conflict_query = "SELECT * FROM cita WHERE personal_id = %s AND fecha_hora = %s"
        conflict = self.db.execute_query(conflict_query, (personal_id, fecha_sql))
        if conflict:
            messagebox.showerror("Error", "El personal ya tiene una cita en la misma fecha y hora")
            return

        insert_query = "INSERT INTO cita (paciente_id, personal_id, fecha_hora, motivo, estado) VALUES (%s, %s, %s, %s, %s)"
        params = (paciente_id, personal_id, fecha_sql, motivo, estado)
        if self.db.execute_insert(insert_query, params):
            messagebox.showinfo("Éxito", "Elemento agregado a la agenda")
            if self.on_save_callback:
                self.on_save_callback()
            self.load_agenda()
        else:
            messagebox.showerror("Error", "No se pudo agregar a la agenda")
