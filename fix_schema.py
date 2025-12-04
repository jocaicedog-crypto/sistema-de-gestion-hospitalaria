#!/usr/bin/env python3
"""
fix_schema.py

Aplica cambios de compatibilidad en la base de datos para que la app funcione
- Crea la vista `usuario` basada en `usuarios` si no existe
- Añade columnas esperadas en `personal` si faltan
- Población de `personal.nombre` desde `nombres` + `apellidos` si aplica
- Inserta usuarios de prueba si no existen (opcional)

Ejecútalo desde la carpeta del proyecto:
    python fix_schema.py

El script usará las variables de entorno `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` si están seteadas.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config.database import DatabaseConnection

DB = DatabaseConnection()
DB.connect()

def run(stmt, params=None):
    res = DB.execute_update(stmt, params) if stmt.strip().lower().startswith(('insert','update','delete','alter','create','drop')) else DB.execute_query(stmt, params)
    return res

try:
    print('1) Intentando crear/actualizar vista `usuario`...')
    view_sql = ("CREATE OR REPLACE VIEW usuario AS\n"
                "SELECT id, nombre, nombre AS username, tipo AS rol, `contraseña` AS constrasena, NULL AS telefono, NULL AS direccion, NULL AS ciudad FROM usuarios;")
    try:
        run(view_sql)
        print('   ✓ Vista `usuario` creada/actualizada')
    except Exception as e:
        print('   ✗ No se pudo crear la vista `usuario`:', DB.last_error)

    print('\n2) Asegurando columnas en tabla `personal`...')
    needed_cols = {
        'nombre': "VARCHAR(200)",
        'username': "VARCHAR(100)",
        'constrasena': "VARCHAR(255)",
        'telefono': "VARCHAR(20)",
        'direccion': "VARCHAR(255)",
        'ciudad': "VARCHAR(100)",
        'rol': "VARCHAR(50)"
    }
    for col, coltype in needed_cols.items():
        try:
            q = ("SELECT COUNT(*) as c FROM information_schema.COLUMNS "
                 "WHERE TABLE_SCHEMA = %s AND TABLE_NAME = %s AND COLUMN_NAME = %s")
            tbl = DB.database
            check = DB.execute_query(q, (tbl, 'personal', col))
            exists = False
            if check and len(check) > 0:
                exists = int(check[0].get('c', 0)) > 0
            if not exists:
                alter = f"ALTER TABLE personal ADD COLUMN {col} {coltype}"
                try:
                    run(alter)
                    print(f"   ✓ Añadida columna 'personal.{col}'")
                except Exception:
                    print(f"   ✗ Falló al añadir 'personal.{col}' -> {DB.last_error}")
            else:
                print(f"   - Columna 'personal.{col}' ya existe")
        except Exception:
            print(f"   ? Error verificando columna {col}: {DB.last_error}")

    print('\n3) Poblando personal.nombre desde nombres/apellidos si aplica...')
    try:
        run("UPDATE personal SET nombre = CONCAT(COALESCE(nombres,''), ' ', COALESCE(apellidos,'')) WHERE (nombre IS NULL OR nombre = '') AND (nombres IS NOT NULL OR apellidos IS NOT NULL)")
        print('   ✓ Actualización ejecutada (si había datos)')
    except Exception:
        print('   ✗ No se pudo ejecutar la actualización de personal.nombre:', DB.last_error)

    print('\n4) Insertando usuarios de prueba si no existen (usuarios->usuario vista)')
    try:
        r = DB.execute_query("SELECT id FROM usuarios WHERE nombre = %s LIMIT 1", ('Paciente Test',))
        if not r:
            iid = DB.execute_insert("INSERT INTO usuarios (nombre, `contraseña`, tipo) VALUES (%s,%s,%s)", ('Paciente Test','pass1234','paciente'))
            if iid:
                print('   ✓ Usuario "Paciente Test" creado en tabla usuarios')
            else:
                print('   ✗ No se pudo crear "Paciente Test":', DB.last_error)
        else:
            print('   - "Paciente Test" ya existe')
    except Exception:
        print('   ✗ Error creando usuario prueba:', DB.last_error)

    try:
        r2 = DB.execute_query("SELECT id FROM usuarios WHERE nombre = %s LIMIT 1", ('Medico Test',))
        if not r2:
            iid2 = DB.execute_insert("INSERT INTO usuarios (nombre, `contraseña`, tipo) VALUES (%s,%s,%s)", ('Medico Test','pass1234','medico'))
            if iid2:
                print('   ✓ Usuario "Medico Test" creado en tabla usuarios')
            else:
                print('   ✗ No se pudo crear "Medico Test":', DB.last_error)
        else:
            print('   - "Medico Test" ya existe')
    except Exception:
        print('   ✗ Error creando usuario prueba 2:', DB.last_error)

    print('\nResultado: operaciones realizadas. Ahora ejecuta `python seed_quick.py` y luego `python main.py` para probar la app.')
    print('Si ves errores, copia aquí la salida completa para que la corrija rápido.')

except Exception as e:
    print('ERROR GENERAL:', str(e))
    print('Detalle último error DB:', DB.last_error)
finally:
    DB.disconnect()
