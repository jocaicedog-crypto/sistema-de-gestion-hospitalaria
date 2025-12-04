from config.database import DatabaseConnection

db = DatabaseConnection()
if db.connect():
    tables = ['usuarios', 'pacientes', 'personal', 'cita', 'atencion', 'factura', 'pago', 'diagnostico', 'prescripcion', 'procedimiento', 'medicamento']
    for tbl in tables:
        try:
            result = db.execute_query(f"DESCRIBE {tbl}")
            if result:
                print(f"\n=== TABLA: {tbl} ===")
                for col in result:
                    print(f"  {col}")
        except Exception as e:
            print(f"\n{tbl}: NO EXISTE O ERROR - {str(e)[:100]}")
    db.disconnect()
else:
    print("No se pudo conectar")
