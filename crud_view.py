import flet as ft
from db_manager import DBManager

db = DBManager()

def crear_vista_crud(page: ft.Page):
    # Campos del formulario
    txt_mat = ft.TextField(label="Matrícula", width=150)
    txt_nombre = ft.TextField(label="Nombre(s)", width=200)
    txt_ap_pat = ft.TextField(label="Apellido Paterno", width=200)
    txt_ap_mat = ft.TextField(label="Apellido Materno", width=200)
    txt_curp = ft.TextField(label="CURP", max_length=18, width=250)
    txt_tel = ft.TextField(label="Teléfono", max_length=10, width=150, 
                           input_filter=ft.InputFilter(allow=True, regex_string=r"[0-9]"))
    
    tabla = ft.DataTable(columns=[
        ft.DataColumn(ft.Text("Matrícula")), ft.DataColumn(ft.Text("Nombre")), 
        ft.DataColumn(ft.Text("Acción"))
    ], rows=[])

    def mostrar_msg(texto):
        page.snack_bar = ft.SnackBar(ft.Text(texto))
        page.snack_bar.open = True
        page.update()

    def cargar_tabla(e=None):
        tabla.rows.clear()
        alumnos = db.obtener_todos()
        for alu in alumnos:
            tabla.rows.append(ft.DataRow(cells=[
                ft.DataCell(ft.Text(alu['matricula'])),
                ft.DataCell(ft.Text(alu['nombre'])),
                ft.DataCell(ft.IconButton(ft.Icons.DELETE, on_click=lambda e, m=alu['matricula']: borrar_conf(m)))
            ]))
        page.update()

    def borrar_conf(matricula):
        def confirmar(e):
            db.ejecutar_query("DELETE FROM alumnos WHERE matricula=%s", (matricula,))
            page.dialog.open = False
            cargar_tabla()
            mostrar_msg("Alumno eliminado")
        
        page.dialog = ft.AlertDialog(title=ft.Text("¿Confirmar?"), 
            actions=[ft.TextButton("Sí", on_click=confirmar), ft.TextButton("No", on_click=lambda e: setattr(page.dialog, "open", False) or page.update())])
        page.dialog.open = True
        page.update()

    def guardar(e):
        query = """INSERT INTO alumnos (matricula, nombre, apellido_paterno, apellido_materno, curp, telefono) 
                   VALUES (%s, %s, %s, %s, %s, %s)"""
        if db.ejecutar_query(query, (txt_mat.value, txt_nombre.value, txt_ap_pat.value, txt_ap_mat.value, txt_curp.value, txt_tel.value)):
            mostrar_msg("Alumno registrado")
            cargar_tabla()
        else:
            mostrar_msg("Error: Revisa los datos")

    cargar_tabla()
    
    return ft.View("/crud", [
        ft.Text("Gestión de Alumnos", size=30, weight="bold"),
        ft.Row([txt_mat, txt_nombre, txt_ap_pat, txt_ap_mat]),
        ft.Row([txt_curp, txt_tel]),
        ft.ElevatedButton("Guardar Alumno", on_click=guardar, bgcolor="#FF007F", color="white"),
        ft.Column([tabla], scroll=ft.ScrollMode.AUTO)
    ])