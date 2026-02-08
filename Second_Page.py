import flet as ft
import pandas as pd
import config  # Importar config aqui
import os
import json

# Arquivo para salvar os caminhos dos containers
SAVE_FILE = "containers.json"

def second_page(page: ft.Page, main_width, height_window, Main_update):
    # Carregar containers salvos
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r") as f:
            saved_containers = json.load(f)
    else:
        saved_containers = []

    # Lista para armazenar os caminhos dos containers
    container_paths = saved_containers.copy()

    def save_containers():
        with open(SAVE_FILE, "w") as f:
            json.dump(container_paths, f)

    def add_container(file_path):
        file_name = os.path.basename(file_path)
        checkbox = ft.Checkbox()
        container = ft.Container(
            content=ft.Column([checkbox, ft.Text(file_name)], 
                              alignment=ft.MainAxisAlignment.CENTER,
                              scroll=ft.ScrollMode.AUTO
                              ),
            width=100,
            height=100,
            padding=10,
            border=ft.border.all(1, ft.colors.BLACK),
            on_click=lambda e: on_container_click(e, container, file_path)
        )
        containers_view.controls.append(container)
        page.update()

    def delete_selected_containers(e):
        selected_paths = [c.content.controls[1].value for c in containers_view.controls if c.content.controls[0].value]
        for path in selected_paths:
            # Encontrar o caminho completo correspondente ao nome do arquivo
            full_path = next((p for p in container_paths if os.path.basename(p) == path), None)
            if full_path:
                container_paths.remove(full_path)
        save_containers()
        containers_view.controls = [c for c in containers_view.controls if not c.content.controls[0].value]
        page.update()

    def file_picker_result(e: ft.FilePickerResultEvent):
        if e.files:
            file_path = e.files[0].path
            df = pd.read_excel(file_path)
            obj_info, numb_line  = config.analysis(df, None)
            container_paths.append(file_path)
            save_containers()
            add_container(file_path)

            config.atualizar_variaveis(file_path, None, None, None, None, df, None, obj_info)

    def on_container_click(e, clicked_container, file_path):
        # Definir todos os containers como brancos
        for container in containers_view.controls:
            container.bgcolor = ft.colors.WHITE
            container.update()
        
        # Definir o container clicado como azul
        clicked_container.bgcolor = ft.colors.BLUE
        clicked_container.update()
        
        config.atualizar_variaveis(file_path, None, None, None, None, None, None, None)
        # Adicione aqui as ações que você deseja realizar ao clicar no container

    file_picker = ft.FilePicker(on_result=file_picker_result)
    page.overlay.clear()
    if ft.FilePicker() not in page.overlay:
        page.overlay.append(file_picker)

    containers_view = ft.GridView(expand=True, runs_count=4, max_extent=120)
    for path in saved_containers:
        add_container(path)

    delete_button = ft.ElevatedButton("Delete Selected", on_click=delete_selected_containers)

    return(
        ft.Container(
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
                                ft.Text(value='PAG.2', color='black', size=32),
                                containers_view,
                                ft.Row(
                                    controls=[
                                        ft.ElevatedButton(text="PAG.1", on_click=lambda e: Main_update(1)),
                                        ft.ElevatedButton(text="BUSCAR", on_click=lambda e: file_picker.pick_files(allowed_extensions=['xlsx'])),
                                        delete_button
                                    ],
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                                )
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER
                        ),
                        alignment=ft.alignment.center
                    )
                ],
                alignment=ft.alignment.center
            )
        )
    )