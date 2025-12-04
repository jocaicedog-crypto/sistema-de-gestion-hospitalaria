#!/usr/bin/env python3
"""
Script de diagnóstico para verificar estado de base de datos
Ayuda a identificar por qué los dropdowns están vacíos
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.database import DatabaseConnection

def main():
    print("=" * 60)
    print("DIAGNÓSTICO DE BASE DE DATOS - Hospital Management System")
    print("=" * 60)
    
    db = DatabaseConnection()
    # Asegurar conexión explícita para el diagnóstico
    try:
        db.connect()
    except Exception:
        pass
    
    try:
        # Verificar conexión
        print("\n1. Verificando conexión a base de datos...")
        test_query = "SELECT 1"
        result = db.execute_query(test_query)
        if result:
            print("   ✓ Conexión exitosa")
        else:
            print("   ✗ Error: Sin conexión a base de datos")
            return
        
        # Verificar tabla usuario
        print("\n2. Verificando tabla 'usuario'...")
        query = "SELECT COUNT(*) as count FROM usuario"
        result = db.execute_query(query)
        if result:
            count = result[0].get('count', 0)
            print(f"   ✓ Tabla usuario existe. Total registros: {count}")
            
            if count > 0:
                print("\n   Primeros 5 registros de usuario:")
                query = "SELECT id, nombre, username, rol FROM usuario LIMIT 5"
                usuarios = db.execute_query(query)
                for usr in usuarios:
                    print(f"   - ID: {usr.get('id')}, Nombre: {usr.get('nombre')}, Usuario: {usr.get('username')}, Rol: {usr.get('rol')}")
            else:
                print("   ⚠ ADVERTENCIA: Tabla usuario vacía")
        
        # Verificar tabla personal
        print("\n3. Verificando tabla 'personal'...")
        query = "SELECT COUNT(*) as count FROM personal"
        result = db.execute_query(query)
        if result:
            count = result[0].get('count', 0)
            print(f"   ✓ Tabla personal existe. Total registros: {count}")
            
            if count > 0:
                print("\n   Primeros 5 registros de personal:")
                query = "SELECT id, nombre, username, rol FROM personal LIMIT 5"
                personal = db.execute_query(query)
                for pers in personal:
                    print(f"   - ID: {pers.get('id')}, Nombre: {pers.get('nombre')}, Usuario: {pers.get('username')}, Rol: {pers.get('rol')}")
            else:
                print("   ⚠ ADVERTENCIA: Tabla personal vacía")
        
        # Verificar tabla pacientes (si existe)
        print("\n4. Verificando tabla 'pacientes'...")
        query = "SELECT COUNT(*) as count FROM pacientes"
        try:
            result = db.execute_query(query)
            if result:
                count = result[0].get('count', 0)
                print(f"   ℹ Tabla pacientes existe. Total registros: {count}")
        except:
            print("   ℹ Tabla pacientes no existe (esperado - los pacientes están en 'usuario')")
        
        # Verificar tabla cita
        print("\n5. Verificando tabla 'cita'...")
        query = "SELECT COUNT(*) as count FROM cita"
        try:
            result = db.execute_query(query)
            if result:
                count = result[0].get('count', 0)
                print(f"   ✓ Tabla cita existe. Total registros: {count}")
        except Exception as e:
            print(f"   ✗ Error: {str(e)}")
        
        # Verificar estructura de tabla usuario
        print("\n6. Estructura de tabla 'usuario':")
        query = "DESCRIBE usuario"
        columns = db.execute_query(query)
        if columns:
            for col in columns:
                print(f"   - {col.get('Field')}: {col.get('Type')}")
        
        # Verificar estructura de tabla personal
        print("\n7. Estructura de tabla 'personal':")
        query = "DESCRIBE personal"
        columns = db.execute_query(query)
        if columns:
            for col in columns:
                print(f"   - {col.get('Field')}: {col.get('Type')}")
        
        # Prueba de insert
        print("\n8. Probando método execute_insert()...")
        try:
            # No haremos insert real, solo verificaremos que el método existe
            if hasattr(db, 'execute_insert'):
                print("   ✓ Método execute_insert() existe")
            else:
                print("   ✗ ERROR: Método execute_insert() no encontrado")
        except Exception as e:
            print(f"   ✗ Error: {str(e)}")
        
        print("\n" + "=" * 60)
        print("RESUMEN DE DIAGNÓSTICO")
        print("=" * 60)
        print("\nSi los dropdowns están vacíos:")
        print("1. ⚠ Si 'usuario' tiene 0 registros → Debes agregar pacientes primero")
        print("2. ⚠ Si 'personal' tiene 0 registros → Debes agregar personal primero")
        print("3. ✓ Si ambas tablas tienen datos → El problema es en la conexión/queries")
        print("\nPruebes: Agrega un paciente con el formulario 'Gestionar Pacientes'")
        print("         Luego vuelve a abrir 'Agendar Cita' para ver si aparece")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n✗ ERROR GENERAL: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        try:
            db.disconnect()
        except Exception:
            pass

if __name__ == "__main__":
    main()
