import os
import traceback
import mysql.connector
from mysql.connector import Error

class DatabaseConnection:
    def __init__(self):
        # Preferir variables de entorno para facilitar configuraciones locales
        self.host = os.getenv('DB_HOST', 'localhost')
        self.user = os.getenv('DB_USER', 'root')
        self.password = os.getenv('DB_PASSWORD', '')
        self.database = os.getenv('DB_NAME', 'hospital_db')
        self.connection = None
        self.last_error = None
        # Intento de conectar automáticamente para evitar errores cuando
        # otros módulos instancien DatabaseConnection sin llamar a connect()
        try:
            self.connect()
        except Exception:
            pass

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            print(f"Conexión exitosa a {self.user}@{self.host}/{self.database}")
        except Error as e:
            err = f"{e}"
            self.last_error = err
            print(f"Error al conectar: {err}")
            traceback.print_exc()
            # No elevar la excepción aquí para que la app pueda manejar la ausencia de DB
            return False
        return True

    def disconnect(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()

    # Compatibilidad: algunos módulos esperan un método close()
    def close(self):
        return self.disconnect()

    def execute_query(self, query, params=None):
        try:
            # Asegurar que la conexión está establecida
            if not self.connection or not getattr(self.connection, 'is_connected', lambda: False)():
                self.connect()
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, params)
            result = cursor.fetchall()
            self.last_error = None
            return result
        except Error as e:
            err = f"{e}"
            self.last_error = err
            print(f"Error en execute_query: {err}")
            return None
        finally:
            try:
                cursor.close()
            except:
                pass

    def execute_update(self, query, params=None):
        try:
            if not self.connection or not getattr(self.connection, 'is_connected', lambda: False)():
                self.connect()
            cursor = self.connection.cursor()
            cursor.execute(query, params)
            self.connection.commit()
            return cursor.rowcount
        except Error as e:
            err = f"{e}"
            self.last_error = err
            print(f"Error en execute_update: {err}")
            return None
        finally:
            try:
                cursor.close()
            except:
                pass

    def execute_insert(self, query, params=None):
        """Insertar datos en la base de datos"""
        try:
            if not self.connection or not getattr(self.connection, 'is_connected', lambda: False)():
                self.connect()
            cursor = self.connection.cursor()
            cursor.execute(query, params)
            self.connection.commit()
            return cursor.lastrowid
        except Error as e:
            err = f"{e}"
            self.last_error = err
            print(f"Error en execute_insert: {err}")
            return None
        finally:
            try:
                cursor.close()
            except:
                pass

    def execute_delete(self, query, params=None):
        """Eliminar datos de la base de datos"""
        try:
            if not self.connection or not getattr(self.connection, 'is_connected', lambda: False)():
                self.connect()
            cursor = self.connection.cursor()
            cursor.execute(query, params)
            self.connection.commit()
            return cursor.rowcount
        except Error as e:
            err = f"{e}"
            self.last_error = err
            print(f"Error en execute_delete: {err}")
            return None
        finally:
            try:
                cursor.close()
            except:
                pass
