import flet as ft

def menu(page: ft.Page, width_menu, height_window, Main_update):
    def handle_change_drawer(e):
        Main_update(e.control.selected_index)
        page.close(drawer)

    drawer = ft.NavigationDrawer(
        on_change=handle_change_drawer,
        bgcolor=ft.colors.BLUE,
        controls=[
            ft.Container(height=12),
            ft.NavigationDrawerDestination(
                label="HOME",
                icon=ft.icons.DOOR_BACK_DOOR_OUTLINED,
                selected_icon=ft.Icon(ft.icons.DOOR_BACK_DOOR),
            ),
            ft.Divider(thickness=2),
            ft.NavigationDrawerDestination(
                icon=ft.Icon(ft.icons.MAIL_OUTLINED),
                label="PAGE 1",
                selected_icon=ft.icons.MAIL,
            ),
            ft.NavigationDrawerDestination(
                icon=ft.Icon(ft.icons.PHONE_OUTLINED),
                label="PAGE 2",
                selected_icon=ft.icons.PHONE,
            ),
        ],
    )

    return ft.Container(
        width=width_menu,
        height=height_window,
        bgcolor=ft.colors.BLUE,
        content=ft.Column(
            controls=[
                ft.Stack(
                    controls=[
                        ft.IconButton(
                            icon=ft.icons.MENU,
                            icon_color=ft.colors.BLACK,
                            icon_size=width_menu / 2,
                            alignment=ft.alignment.top_center,
                            on_click=lambda e: page.open(drawer)
                        ),
                    ],
                    alignment=ft.alignment.top_center
                )
            ]
        )
    )