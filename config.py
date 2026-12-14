import mysql.connector
from mysql.connector import Error

class Conexion:
    def __init__(self):
        self.host = "localhost"
        self.port = 3306
        self.user = "root"
        self.password = ""
        self.database = "restaurante_fossy"

    def conectar(self):
        try:
            conexion = mysql.connector.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                database=self.database
            )
            return conexion
        except Error as e:
            print(f"Error al conectar a MySQL: {e}")
            return None
