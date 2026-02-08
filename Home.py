import flet as ft

def home(page: ft.Page, main_width, height_window, Main_update):
    return ft.Container(
        width=main_width,
        height=height_window,
        expand=True,
        bgcolor=ft.colors.WHITE,
        alignment=ft.alignment.center,
        content=ft.Stack(
            controls=[
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text(value='HOME', color='black', size=32),
                            ft.ElevatedButton(text="PAG.1", on_click=lambda _: Main_update(1))
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    )
                )
            ],
            alignment=ft.alignment.center
        )
    )