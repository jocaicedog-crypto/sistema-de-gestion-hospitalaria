import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from config.database import DatabaseConnection
from auth.permissions import has_role

class PagoForm:
    def __init__(self, parent, on_save_callback):
        self.on_save_callback = on_save_callback
        self.db = DatabaseConnection()
        self.db.connect()

        self.window = tk.Toplevel(parent)
        self.window.title("Registrar Pago")
        self.window.geometry("900x700")
        self.window.configure(bg="#f0f4f8")

        header = tk.Frame(self.window, bg="#27ae60")
        header.pack(fill=tk.X)
        title = tk.Label(header, text="Formulario de Pago", font=("Segoe UI", 18, "bold"), bg="#27ae60", fg="#fff")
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
        tk.Button(button_frame, text="Registrar Pago", font=("Segoe UI", 12, "bold"), bg="#27ae60", fg="#fff", relief=tk.FLAT, cursor="hand2", command=self.save_pago, padx=30, pady=10).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Cancelar", font=("Segoe UI", 12, "bold"), bg="#666", fg="#fff", relief=tk.FLAT, cursor="hand2", command=self.window.destroy, padx=30, pady=10).pack(side=tk.LEFT, padx=5)

    def create_form_fields(self, parent):
        fields = [
            ("Factura", "combo", self.get_facturas()),
            ("Monto Pagado", "text"),
            ("Método de Pago", "combo", ["Efectivo", "Tarjeta Crédito", "Tarjeta Débito", "Transferencia", "Cheque"]),
        ]
        self.form_data = {}
        for field in fields:
            self.create_field(parent, field[0], field[1], field[2] if len(field) > 2 else None)

    def create_field(self, parent, label, field_type, options=None):
        frame = tk.Frame(parent, bg="#f0f4f8")
        frame.pack(fill=tk.X, padx=20, pady=10)
        label_widget = tk.Label(frame, text=label, font=("Segoe UI", 11, "bold"), bg="#f0f4f8", fg="#27ae60", width=20, anchor=tk.W)
        label_widget.pack(side=tk.LEFT, padx=(0, 10))
        
        if field_type == "text":
            entry = tk.Entry(frame, font=("Segoe UI", 11), width=40, relief=tk.FLAT, bg="#fff", fg="#333")
            entry.pack(side=tk.LEFT, ipady=8, padx=5)
            self.form_data[label] = entry
        elif field_type == "combo":
            combo = ttk.Combobox(frame, values=options, font=("Segoe UI", 11), width=37, state="readonly")
            combo.pack(side=tk.LEFT, ipady=8, padx=5)
            self.form_data[label] = combo

    def get_facturas(self):
        # Build a mapping of display -> factura_id for robust selection
        self.facturas_map = {}
        try:
            # Comparación case-insensitive para estado
            query = "SELECT factura_id, total, estado FROM factura WHERE LOWER(estado) != 'pagada' LIMIT 200"
            rows = self.db.execute_query(query)
            if rows and len(rows) > 0:
                displays = []
                for r in rows:
                    fid = r.get('factura_id')
                    total = r.get('total') or ''
                    estado = r.get('estado') or ''
                    if fid:
                        display = f"Factura #{fid} - {total} - {estado}"
                        displays.append(display)
                        self.facturas_map[display] = fid
                if displays:
                    return displays
        except Exception as e:
            import sys
            print(f"Error en get_facturas: {str(e)}", file=sys.stderr)
        # Si hay error o no hay facturas, devolver lista vacía para que el combobox muestre placeholder
        return []

    def save_pago(self):
        # Verificar permisos: admin, enfermero, paciente (pueden registrar pagos)
        if not has_role(['admin', 'enfermero', 'paciente']):
            messagebox.showerror("Acceso denegado", "No tiene permisos para registrar pagos.")
            return
        
        try:
            factura_display = self.form_data["Factura"].get()
            monto = self.form_data["Monto Pagado"].get().strip()
            metodo = self.form_data["Método de Pago"].get()

            if not all([factura_display, monto, metodo]):
                messagebox.showerror("Error", "Completa todos los campos obligatorios")
                return

            try:
                monto_float = float(monto)
            except:
                messagebox.showerror("Error", "Monto debe ser un número")
                return

            # Obtener factura_id desde el mapa construido en get_facturas
            factura_id = None
            try:
                factura_id = self.facturas_map.get(factura_display)
            except Exception:
                factura_id = None
            if not factura_id:
                # Fallback: intentar extraer número con parsing simple
                try:
                    factura_id_str = factura_display.split('#')[1].split(' ')[0]
                    factura_id = int(factura_id_str)
                except Exception:
                    messagebox.showerror("Error", "Factura seleccionada inválida")
                    return

            fecha_pago = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            insert_query = "INSERT INTO pago (factura_id, monto, fecha, metodo) VALUES (%s, %s, %s, %s)"
            params = (factura_id, monto_float, fecha_pago, metodo)

            if self.db.execute_insert(insert_query, params):
                messagebox.showinfo("Éxito", "Pago registrado correctamente")
                self.db.disconnect()
                self.window.destroy()
                self.on_save_callback()
            else:
                messagebox.showerror("Error", "No se pudo registrar el pago")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar: {str(e)}")
