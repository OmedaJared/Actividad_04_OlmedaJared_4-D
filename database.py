import mysql.connector

class DBManager:
    def __init__(self):
        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="sistema_alumnos"
        )
    
    def insertar_alumno(self, datos):
        cursor = self.db.cursor()
        query = "INSERT INTO alumnos (matricula, nombre, ...) VALUES (%s, %s, ...)"
        cursor.execute(query, datos)
        self.db.commit()