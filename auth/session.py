# auth/session.py
# Gestión de sesión de usuario (singleton pattern)

_current_user = None

def set_current_user(user_dict):
    """Establecer el usuario actual en la sesión"""
    global _current_user
    _current_user = user_dict

def get_current_user():
    """Obtener el usuario actual de la sesión"""
    return _current_user

def clear_current_user():
    """Limpiar la sesión al logout"""
    global _current_user
    _current_user = None

def get_user_role():
    """Obtener el rol del usuario actual"""
    user = get_current_user()
    if user:
        return user.get('rol', 'paciente')
    return 'guest'
