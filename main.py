import flet as ft
from login import crear_vista_login
from crud_view import crear_vista_crud
# Importamos la vista de tareas que creamos anteriormente
from tareas_view import crear_vista_tareas

def main(page: ft.Page):
    # Configuración de la ventana
    page.title = "NEO-CRUD // Sistema Escolar"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#121212"
    page.window.width = 1000
    page.window.height = 700

    def ir_al_crud(e):
        page.go("/crud")

    def route_change(route):
        page.views.clear()
        
        try:
            if page.route == "/":
                vista = crear_vista_login(page, ir_al_crud)
            elif page.route == "/crud":
                vista = crear_vista_crud(page)
            elif page.route == "/tareas":
                # AQUÍ ESTABA EL ERROR, AHORA ESTÁ DENTRO DE LA FUNCIÓN
                vista = crear_vista_tareas(page)
            else:
                vista = crear_vista_login(page, ir_al_crud)
            
            page.views.append(vista)
        except Exception as e:
            print(f"--- ERROR DETALLADO EN LA VISTA ---")
            print(f"Detalle: {str(e)}")
            page.views.append(
                ft.View("/", [ft.Text(f"Error: {e}", color="red")])
            )
        
        page.update()

    page.on_route_change = route_change
    page.go("/")

if __name__ == "__main__":
    ft.app(target=main)