from mysql.connector import Error
from config import Conexion

class PlatoModel:
    def __init__(self):
        self.db = Conexion()

    def listar(self):
        conexion = self.db.conectar()
        if not conexion:
            return []
        try:
            cursor = conexion.cursor()
            sql = """
                SELECT p.id_plato, p.nombre, p.precio, c.nombre, p.imagen
                FROM platos p
                INNER JOIN categorias c ON p.id_categoria = c.id_categoria
                ORDER BY p.id_plato ASC
            """
            cursor.execute(sql)
            return cursor.fetchall()
        except Error as e:
            print(f"Error al listar platos: {e}")
            return []
        finally:
            conexion.close()

    def crear(self, nombre, precio, id_categoria, imagen):
        conexion = self.db.conectar()
        if not conexion:
            return False, "No hay conexión con la base de datos."
        try:
            cursor = conexion.cursor()
            sql = "INSERT INTO platos (nombre, precio, id_categoria, imagen) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (nombre, precio, id_categoria, imagen))
            conexion.commit()
            return True, "Plato registrado correctamente."
        except Error as e:
            return False, f"Error de base de datos: {e}"
        finally:
            conexion.close()

    def actualizar(self, id_plato, nombre, precio, id_categoria, imagen):
        conexion = self.db.conectar()
        if not conexion:
            return False, "No hay conexión con la base de datos."
        try:
            cursor = conexion.cursor()
            sql = """
                UPDATE platos 
                SET nombre = %s, precio = %s, id_categoria = %s, imagen = %s 
                WHERE id_plato = %s
            """
            cursor.execute(sql, (nombre, precio, id_categoria, imagen, id_plato))
            conexion.commit()
            return True, "Plato actualizado correctamente."
        except Error as e:
            return False, f"Error de base de datos: {e}"
        finally:
            conexion.close()

    def eliminar(self, id_plato):
        conexion = self.db.conectar()
        if not conexion:
            return False, "No hay conexión con la base de datos."
        try:
            cursor = conexion.cursor()
            cursor.execute("DELETE FROM platos WHERE id_plato = %s", (id_plato,))
            conexion.commit()
            return True, "Plato eliminado correctamente."
        except Error as e:
            return False, f"No se puede eliminar este plato: {e}"
        finally:
            conexion.close()
