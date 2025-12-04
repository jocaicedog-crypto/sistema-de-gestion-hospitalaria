import os
from dotenv import load_dotenv
load_dotenv()

import mysql.connector
from mysql.connector import Error
from lib.logger import logger


class DatabaseConnection:
    def __init__(self):
        self.config = {
            'host': os.environ.get('DB_HOST', 'localhost'),
            'user': os.environ.get('DB_USER', 'root'),
            'password': os.environ.get('DB_PASS', ''),
            'database': os.environ.get('DB_NAME', 'hospital_db'),
            'port': int(os.environ.get('DB_PORT', 3306)),
        }
        self.connection = None

    def connect(self):
        """Conectar a la base de datos"""
        try:
            self.connection = mysql.connector.connect(**self.config)
            if self.connection.is_connected():
                logger.info("Conexión exitosa a la base de datos")
                return True
        except Error as e:
            logger.error(f"Error al conectar: {e}")
            return False

    def disconnect(self):
        """Desconectar de la base de datos"""
        if self.connection and self.connection.is_connected():
            try:
                self.connection.close()
            except Exception:
                pass

    def execute_query(self, query, params=None):
        """Ejecutar una consulta SELECT"""
        try:
            if not self.connection or not self.connection.is_connected():
                raise Error("No hay conexión activa a la base de datos")
            cursor = self.connection.cursor(dictionary=True)
            try:
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                result = cursor.fetchall()
                return result
            finally:
                try:
                    cursor.close()
                except Exception:
                    pass
        except Error as e:
            logger.exception(f"Error ejecutando consulta: {e}")
            raise

    def execute_insert(self, query, params):
        """Ejecutar INSERT"""
        try:
            if not self.connection or not self.connection.is_connected():
                raise Error("No hay conexión activa a la base de datos")
            cursor = self.connection.cursor()
            try:
                cursor.execute(query, params)
                self.connection.commit()
                logger.info("Datos insertados correctamente")
                return True
            except Error:
                try:
                    self.connection.rollback()
                except Exception:
                    pass
                logger.exception("Error durante INSERT, rollback ejecutado")
                raise
            finally:
                try:
                    cursor.close()
                except Exception:
                    pass

    def execute_update(self, query, params):
        """Ejecutar UPDATE"""
        try:
            if not self.connection or not self.connection.is_connected():
                raise Error("No hay conexión activa a la base de datos")
            cursor = self.connection.cursor()
            try:
                cursor.execute(query, params)
                self.connection.commit()
                logger.info("Datos actualizados correctamente")
                return True
            except Error:
                try:
                    self.connection.rollback()
                except Exception:
                    pass
                logger.exception("Error durante UPDATE, rollback ejecutado")
                raise
            finally:
                try:
                    cursor.close()
                except Exception:
                    pass

    def execute_delete(self, query, params):
        """Ejecutar DELETE"""
        try:
            if not self.connection or not self.connection.is_connected():
                raise Error("No hay conexión activa a la base de datos")
            cursor = self.connection.cursor()
            try:
                cursor.execute(query, params)
                self.connection.commit()
                logger.info("Datos eliminados correctamente")
                return True
            except Error:
                try:
                    self.connection.rollback()
                except Exception:
                    pass
                logger.exception("Error durante DELETE, rollback ejecutado")
                raise
            finally:
                try:
                    cursor.close()
                except Exception:
                    pass

if __name__ == "__main__":
    db = DatabaseConnection()
    if db.connect():
        print("La conexión ha sido verificada correctamente.")
        db.disconnect()
    else:
        print("No se pudo establecer la conexión.")
