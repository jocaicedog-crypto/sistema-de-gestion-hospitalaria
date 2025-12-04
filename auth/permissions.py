# auth/permissions.py
# Control de acceso basado en roles (RBAC)

from auth.session import get_current_user
from tkinter import messagebox
from functools import wraps

def has_role(allowed_roles):
    """
    Verifica si el usuario actual tiene uno de los roles permitidos.
    
    Args:
        allowed_roles: lista de roles permitidos (ej: ['admin', 'enfermero'])
    
    Returns:
        bool: True si tiene permiso, False si no
    """
    def normalize(r):
        if r is None:
            return ''
        s = str(r).strip().lower()
        # Map common variants to canonical roles
        if s in ('enfermero', 'enfermera'):
            return 'enfermera'
        if s in ('medico', 'médico'):
            return 'medico'
        if s in ('admin', 'administrador'):
            return 'admin'
        if s in ('paciente', 'patient'):
            return 'paciente'
        return s

    user = get_current_user()
    if not user:
        return False
    try:
        user_role = normalize(user.get('rol', 'paciente'))
        allowed_norm = [normalize(r) for r in allowed_roles]
        return user_role in allowed_norm
    except Exception:
        return False

def require_roles(allowed_roles):
    """
    Decorador que verifica permisos antes de ejecutar una función.
    
    Args:
        allowed_roles: lista de roles permitidos
    
    Ejemplo:
        @require_roles(['admin', 'enfermero'])
        def save_medicamento(self):
            # lógica...
    """
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if has_role(allowed_roles):
                return fn(*args, **kwargs)
            else:
                try:
                    messagebox.showerror(
                        "Acceso denegado",
                        "No tiene permisos para realizar esta acción."
                    )
                except Exception:
                    pass
                return None
        return wrapper
    return decorator

def is_admin():
    """Alias: verifica si el usuario es admin"""
    return has_role(['admin'])

def is_medical_staff():
    """Alias: verifica si es personal médico (admin, medico, enfermero)"""
    return has_role(['admin', 'medico', 'enfermero'])

def is_patient():
    """Alias: verifica si es paciente"""
    return has_role(['paciente'])
