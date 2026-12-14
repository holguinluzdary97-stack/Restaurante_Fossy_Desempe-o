from mysql.connector import Error
from config import Conexion

class CategoriaModel:
    def __init__(self):
        self.db = Conexion()

    def listar(self):
        conexion = self.db.conectar()
        if not conexion:
            return []
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT id_categoria, nombre FROM categorias ORDER BY id_categoria ASC")
            return cursor.fetchall()
        except Error as e:
            print(f"Error al listar categorías: {e}")
            return []
        finally:
            conexion.close()

    def crear(self, nombre):
        conexion = self.db.conectar()
        if not conexion:
            return False, "No hay conexión con la base de datos."
        try:
            cursor = conexion.cursor()
            cursor.execute("INSERT INTO categorias (nombre) VALUES (%s)", (nombre,))
            conexion.commit()
            return True, "Categoría registrada correctamente."
        except Error as e:
            return False, f"Error de base de datos: {e}"
        finally:
            conexion.close()

    def actualizar(self, id_categoria, nombre):
        conexion = self.db.conectar()
        if not conexion:
            return False, "No hay conexión con la base de datos."
        try:
            cursor = conexion.cursor()
            cursor.execute("UPDATE categorias SET nombre = %s WHERE id_categoria = %s", (nombre, id_categoria))
            conexion.commit()
            return True, "Categoría actualizada correctamente."
        except Error as e:
            return False, f"Error de base de datos: {e}"
        finally:
            conexion.close()

    def eliminar(self, id_categoria):
        conexion = self.db.conectar()
        if not conexion:
            return False, "No hay conexión con la base de datos."
        try:
            cursor = conexion.cursor()
            cursor.execute("DELETE FROM categorias WHERE id_categoria = %s", (id_categoria,))
            conexion.commit()
            return True, "Categoría eliminada correctamente."
        except Error as e:
            return False, f"No se puede eliminar (puede tener platos asociados): {e}"
        finally:
            conexion.close()
