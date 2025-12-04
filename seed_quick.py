#!/usr/bin/env python3
"""
Seed rápido para pruebas: inserta un paciente y un personal si no existen.
Ejecuta antes de `python main.py` para asegurarte que dropdowns muestran datos.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config.database import DatabaseConnection

DB = DatabaseConnection()
DB.connect()

try:
    # Crear objetos de compatibilidad para la aplicación
    # 1) Crear vista 'usuario' basada en la tabla 'usuarios' si no existe
    create_view_q = """
    CREATE OR REPLACE VIEW usuario AS
    SELECT id, nombre, nombre AS username, tipo AS rol, `contraseña` AS constrasena, NULL AS telefono, NULL AS direccion, NULL AS ciudad
    FROM usuarios;
    """
    try:
        DB.execute_update(create_view_q)
        print("Vista 'usuario' creada/actualizada para compatibilidad.")
    except Exception as e:
        print("No se pudo crear la vista 'usuario':", DB.last_error)

    # 2) Asegurar columnas mínimas en tabla 'personal' usadas por la app
    # Añadir columnas si no existen
    alter_personal_stmts = [
        "ALTER TABLE personal ADD COLUMN IF NOT EXISTS nombre VARCHAR(200)",
        "ALTER TABLE personal ADD COLUMN IF NOT EXISTS username VARCHAR(100)",
        "ALTER TABLE personal ADD COLUMN IF NOT EXISTS constrasena VARCHAR(255)",
        "ALTER TABLE personal ADD COLUMN IF NOT EXISTS telefono VARCHAR(20)",
        "ALTER TABLE personal ADD COLUMN IF NOT EXISTS direccion VARCHAR(255)",
        "ALTER TABLE personal ADD COLUMN IF NOT EXISTS ciudad VARCHAR(100)",
        "ALTER TABLE personal ADD COLUMN IF NOT EXISTS rol VARCHAR(50)"
    ]
    for s in alter_personal_stmts:
        try:
            DB.execute_update(s)
        except Exception:
            # MySQL older versions may not support IF NOT EXISTS in ALTER; ignore errores
            pass

    # Intentar poblar columna 'nombre' a partir de 'nombres' y 'apellidos' si están vacías
    try:
        DB.execute_update("UPDATE personal SET nombre = CONCAT(nombres, ' ', apellidos) WHERE (nombre IS NULL OR nombre = '') AND (nombres IS NOT NULL)")
    except Exception:
        pass

    # Verificar conexión
    test = DB.execute_query("SELECT 1")
    if test is None:
        print("ERROR: No se pudo conectar a la base de datos. Revisa credenciales y que MySQL esté corriendo.")
        print(f"Último error: {DB.last_error}")
        sys.exit(1)
    print("Conexión OK")

    # Crear paciente de prueba
    username_p = 'test_paciente'
    nome_p = 'Paciente Test'
    q = "SELECT id FROM usuario WHERE username = %s LIMIT 1"
    r = DB.execute_query(q, (username_p,))
    if r:
        print(f"Paciente ya existe: {username_p}")
    else:
        try:
            from lib.security import hash_password
            pw = hash_password('pass1234')
        except Exception:
            pw = 'pass1234'
        insert = "INSERT INTO usuario (nombre, telefono, direccion, ciudad, constrasena, rol, username) VALUES (%s,%s,%s,%s,%s,%s,%s)"
        iid = DB.execute_insert(insert, (nome_p, '000000000', 'Direccion Test', 'Ciudad', pw, 'paciente', username_p))
        if iid:
            print(f"Paciente creado con id {iid}")
        else:
            print("No se pudo crear paciente. Último error:", DB.last_error)

    # Crear personal de prueba
    username_s = 'test_personal'
    nome_s = 'Medico Test'
    q2 = "SELECT id FROM personal WHERE username = %s LIMIT 1"
    r2 = DB.execute_query(q2, (username_s,))
    if r2:
        print(f"Personal ya existe: {username_s}")
    else:
        try:
            from lib.security import hash_password
            pw2 = hash_password('pass1234')
        except Exception:
            pw2 = 'pass1234'
        insert2 = "INSERT INTO personal (nombre, telefono, direccion, ciudad, constrasena, rol, username) VALUES (%s,%s,%s,%s,%s,%s,%s)"
        iid2 = DB.execute_insert(insert2, (nome_s, '111111111', 'Direccion Test', 'Ciudad', pw2, 'medico', username_s))
        if iid2:
            print(f"Personal creado con id {iid2}")
        else:
            print("No se pudo crear personal. Último error:", DB.last_error)

    print('\nPrueba completada. Ahora abre la app y revisa Agendar Cita o Ver Pacientes.')
finally:
    DB.disconnect()
