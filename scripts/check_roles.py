#!/usr/bin/env python3
import sys
sys.path.insert(0, '.')
from config.database import DatabaseConnection

db = DatabaseConnection()
if db.connect():
    print("\n=== USUARIOS EN BD ===")
    result = db.execute_query("SELECT id, nombre, rol FROM usuario LIMIT 20")
    if result:
        for row in result:
            print(f"ID: {row.get('id')}, Nombre: {row.get('nombre')}, Rol: '{row.get('rol')}'")
    else:
        print("No hay usuarios")
    
    print("\n=== ROLES ÚNICOS ===")
    result = db.execute_query("SELECT DISTINCT rol FROM usuario")
    if result:
        for row in result:
            print(f"  - '{row.get('rol')}'")
    else:
        print("No hay roles")
    
    print("\n=== PERSONAL EN BD ===")
    result = db.execute_query("SELECT id, nombre FROM personal LIMIT 10")
    if result:
        for row in result:
            print(f"ID: {row.get('id')}, Nombre: {row.get('nombre')}")
    else:
        print("No hay personal")
    
    print("\n=== MEDICAMENTOS EN BD ===")
    result = db.execute_query("SELECT med_id, nombre FROM medicamento LIMIT 10")
    if result:
        for row in result:
            print(f"ID: {row.get('med_id')}, Nombre: {row.get('nombre')}")
    else:
        print("No hay medicamentos")
    
    db.disconnect()
else:
    print("No se pudo conectar a BD")
