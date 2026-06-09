import flet as ft
import bcrypt

def crear_vista_login(page: ft.Page, navegar_al_crud):
    txt_usuario = ft.TextField(label="Usuario")
    txt_password = ft.TextField(label="Contraseña", password=True)

    def validar_click(e):
        # Simulación: Aquí compararías con la BD
        if txt_usuario.value == "admin":
            navegar_al_crud(None)
        else:
            page.show_snack_bar(ft.SnackBar(ft.Text("Login fallido")))
            page.update()

    return ft.View(
        "/",
        [
            ft.Container(
                content=ft.Column([
                    ft.Text("Inicio de Sesión", size=30),
                    txt_usuario, txt_password,
                    ft.ElevatedButton("Ingresar", on_click=validar_click)
                ]),
                bgcolor="#1E1E24", padding=50, border_radius=20
            )
        ],
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER
    )