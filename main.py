import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageDraw, ImageFont, ImageTk
from screens.login import LoginScreen
from screens.dashboard import DashboardScreen
import os

class HospitalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestión Hospitalaria")
        self.root.geometry("1200x700")
        self.root.configure(bg="#f0f4f8")
        
        # Configurar estilo
        self.setup_styles()
        
        # Iniciar con pantalla de login
        self.show_login()
    
    def setup_styles(self):
        """Configurar estilos de la aplicación"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Colores principales
        self.primary_color = "#0066cc"
        self.secondary_color = "#00b386"
        self.accent_color = "#ff6b6b"
        self.bg_color = "#f0f4f8"
        self.card_bg = "#ffffff"
        
    def show_login(self):
        """Mostrar pantalla de login"""
        self.clear_window()
        login_screen = LoginScreen(self.root, self.show_dashboard)
        
    def show_dashboard(self):
        """Mostrar dashboard principal"""
        self.clear_window()
        dashboard_screen = DashboardScreen(self.root, self.show_login)
    
    def clear_window(self):
        """Limpiar todos los widgets de la ventana"""
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = HospitalApp(root)
    root.mainloop()
