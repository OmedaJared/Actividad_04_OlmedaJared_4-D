import mysql.connector
from mysql.connector import Error

class DBManager:
    def __init__(self):
        self.conexion = None
        self.conectar()

    def conectar(self):
        try:
            self.conexion = mysql.connector.connect(
                host="localhost", user="root", password="", database="sistema_alumnos"
            )
            return True
        except Error:
            return False

    def ejecutar_query(self, query, params=None):
        if not self.conexion or not self.conexion.is_connected(): self.conectar()
        try:
            cursor = self.conexion.cursor()
            cursor.execute(query, params or ())
            self.conexion.commit()
            return True
        except Error as e:
            print(f"Error en query: {e}")
            return False

    def obtener_todos(self):
        if not self.conexion or not self.conexion.is_connected(): self.conectar()
        try:
            cursor = self.conexion.cursor(dictionary=True)
            cursor.execute("SELECT * FROM alumnos")
            return cursor.fetchall()
        except: return []

    def obtener_tareas(self):
        if not self.conexion or not self.conexion.is_connected(): self.conectar()
        try:
            cursor = self.conexion.cursor(dictionary=True)
            cursor.execute("SELECT * FROM tareas")
            return cursor.fetchall()
        except: return []