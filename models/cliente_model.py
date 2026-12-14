from mysql.connector import Error
from config import Conexion

class ClienteModel:
    def __init__(self):
        self.db = Conexion()

    def listar(self, filtro=""):
        conexion = self.db.conectar()
        if not conexion:
            return []
        try:
            cursor = conexion.cursor()
            if filtro:
                sql = """
                    SELECT id_cliente, nombre, telefono, correo 
                    FROM clientes 
                    WHERE nombre LIKE %s OR telefono LIKE %s 
                    ORDER BY id_cliente ASC
                """
                param = f"%{filtro}%"
                cursor.execute(sql, (param, param))
            else:
                cursor.execute("SELECT id_cliente, nombre, telefono, correo FROM clientes ORDER BY id_cliente ASC")
            return cursor.fetchall()
        except Error as e:
            print(f"Error al listar clientes: {e}")
            return []
        finally:
            conexion.close()

    def crear(self, nombre, telefono, correo):
        conexion = self.db.conectar()
        if not conexion:
            return False, "No hay conexión con la base de datos."
        try:
            cursor = conexion.cursor()
            sql = "INSERT INTO clientes (nombre, telefono, correo) VALUES (%s, %s, %s)"
            cursor.execute(sql, (nombre, telefono, correo))
            conexion.commit()
            return True, "Cliente registrado correctamente."
        except Error as e:
            return False, f"Error de base de datos: {e}"
        finally:
            conexion.close()

    def actualizar(self, id_cliente, nombre, telefono, correo):
        conexion = self.db.conectar()
        if not conexion:
            return False, "No hay conexión con la base de datos."
        try:
            cursor = conexion.cursor()
            sql = "UPDATE clientes SET nombre = %s, telefono = %s, correo = %s WHERE id_cliente = %s"
            cursor.execute(sql, (nombre, telefono, correo, id_cliente))
            conexion.commit()
            return True, "Cliente actualizado correctamente."
        except Error as e:
            return False, f"Error de base de datos: {e}"
        finally:
            conexion.close()

    def eliminar(self, id_cliente):
        conexion = self.db.conectar()
        if not conexion:
            return False, "No hay conexión con la base de datos."
        try:
            cursor = conexion.cursor()
            cursor.execute("DELETE FROM clientes WHERE id_cliente = %s", (id_cliente,))
            conexion.commit()
            return True, "Cliente eliminado correctamente."
        except Error as e:
            return False, f"No se puede eliminar este cliente: {e}"
        finally:
            conexion.close()
