import flet as ft
import pandas as pd
from Menu import menu
from Home import home
from First_Page import first_page
from Second_Page import second_page
from PRMT_Page import prmt_page
import config
import ESP

def main(page: ft.Page):
    # Valor inicial
    width_menu = page.width * 0.05
    main_width = page.width * 0.975
    height_window = page.window.height
   
    page.adaptive = True
    page.window.center()
    table_width = main_width * 0.3
    table_height = height_window * 0.5

    # Definição e atualização de interface
    def Main_update(n):
        Interface.controls.clear()
        Interface.update()

        delta = {0: home(page, main_width, height_window, Main_update), 
                 1: first_page(page, main_width, height_window, table_width, table_height, Main_update), 
                 2: second_page(page, main_width, height_window,Main_update), 
                 3: prmt_page(page, main_width, height_window, config.df, Main_update)}
        Interface.controls.append(menu(page, width_menu, height_window, Main_update))
        Interface.controls.append(delta[n])
        Interface.update()

    Interface = ft.Row(
        controls=[
            menu(page, width_menu, height_window, Main_update),
            home(page, main_width, height_window, Main_update),
        ],
        alignment=ft.MainAxisAlignment.SPACE_AROUND,
        expand=True
    )

    page.add(Interface)

if __name__ == '__main__':
    ft.app(target=main, assets_dir='assets')