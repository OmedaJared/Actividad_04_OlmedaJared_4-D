import flet as ft
from db_manager import DBManager

db = DBManager()

def crear_vista_tareas(page: ft.Page):
    txt_materia = ft.TextField(label="Materia")
    txt_desc = ft.TextField(label="Descripción de la tarea")
    lista_tareas = ft.Column()

    def cargar_tareas():
        lista_tareas.controls.clear()
        tareas = db.obtener_tareas() # Debes agregar este método en db_manager.py
        for t in tareas:
            lista_tareas.controls.append(
                ft.ListTile(
                    title=ft.Text(f"{t['materia']}: {t['descripcion']}"),
                    trailing=ft.IconButton(ft.Icons.DELETE, on_click=lambda e, id=t['id']: borrar(id))
                )
            )
        page.update()

    def agregar(e):
        db.ejecutar_query("INSERT INTO tareas (materia, descripcion) VALUES (%s, %s)", 
                          (txt_materia.value, txt_desc.value))
        cargar_tareas()

    def borrar(id):
        db.ejecutar_query("DELETE FROM tareas WHERE id=%s", (id,))
        cargar_tareas()

    cargar_tareas()
    return ft.View("/tareas", [
        ft.Text("Gestión de Tareas", size=25),
        txt_materia, txt_desc,
        ft.ElevatedButton("Agregar Tarea", on_click=agregar),
        lista_tareas
    ])