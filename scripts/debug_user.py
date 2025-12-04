import argparse
import json
from config.database import DatabaseConnection

parser = argparse.ArgumentParser(description='Debug user lookup')
parser.add_argument('--user', '-u', required=True, help='Nombre de usuario a buscar (campo nombre)')
args = parser.parse_args()

db = DatabaseConnection()
if not db.connect():
    print('ERROR: no se pudo conectar a la base de datos. Revisa .env y la configuración de Laragon.')
    raise SystemExit(2)

query = "SELECT * FROM usuarios WHERE nombre = %s"
try:
    result = db.execute_query(query, (args.user,))
    if not result:
        print(f"Usuario '{args.user}' NO encontrado en la tabla 'usuarios'.")
    else:
        row = result[0]
        # Mostrar el row en JSON (sin modificar) para inspección
        print('Fila encontrada:')
        # Convert bytes to str if any
        for k, v in row.items():
            if isinstance(v, (bytes, bytearray)):
                row[k] = v.decode('utf-8', errors='replace')
        print(json.dumps(row, indent=2, ensure_ascii=False))
finally:
    db.disconnect()
