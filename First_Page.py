import flet as ft
import config
import ESP


def first_page(page: ft.Page, main_width, height_window, table_width, table_height, Main_update):
    config.atualizar_variaveis(None, None, None, None, None, None, None, None)
    config.analysis(config.df,None)

    # Edição do excel
    def excel_update(df, numb_line, obj_info):
        try:
            # Atualizar a linha específica no DataFrame
            for col in obj_info.columns:
                df.loc[numb_line, col] = obj_info[col].values[0]

            # Salvar as mudanças de volta no arquivo Excel
            df.to_excel(config.file_path, index=False)
        except:
            pass
        
    # Configuração do sistema de informações dos itens
    display = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO
    )
    display.controls.clear()

    def create_container(obj_info, numb_line):
        #nonlocal input_field
        config.container_count += 1
        container_id = f"container-{config.container_count}"
        def delete_container(e):
            for container in config.containers:
                if container.data == container_id:
                    ESP.enviar_mensagem(f"D{obj_info['Tag'].iloc[0]}")
                    config.containers.remove(container)
                    break
            update_display()

        # Campo de entrada para o valor
        input_field = ft.TextField(label="Digite um valor")

        def update_container(e, container_id, obj_info):
            for container in config.containers:
                if container.data == container_id:
                    input_field.value = 0
                    for i in range(1, len(container.content.controls) - 2):
                        pos = i-1
                        if pos < len(obj_info.columns):
                            container.content.controls[i].value = f"{obj_info.columns[pos]}: {obj_info.iloc[0, pos]}" 
                    container.update()
                    update_display()
                    break

        # Configuração do sistema de atualização de valores
        # Função para atualizar o valor exibido
        def update_value(e,new_value, obj_info, container_id, numb_line):
            global current_value
            current_value = max(0, new_value)  # Garante que o valor não seja menor que 0
            obj_info.loc[0,"Quantidade"] = current_value

            update_container(e, container_id, obj_info)
            excel_update(config.df, numb_line, obj_info)
            page.update()

        # Função para adicionar o valor digitado
        def add_value(e, obj_info, container_id, numb_line):
            try:
                current_value = obj_info.loc[0, "Quantidade"]
                value_to_add = int(input_field.value)

                update_value(e,(current_value + value_to_add), obj_info, container_id, numb_line)
            except ValueError:
                pass  # Ignora valores não numéricos

        # Função para subtrair o valor digitado
        def subtract_value(e, obj_info, container_id, numb_line):
            try:
                current_value = obj_info.loc[0, "Quantidade"]
                value_to_subtract = int(input_field.value)

                subtracted = current_value - value_to_subtract
                if subtracted >=0:
                    update_value(e,subtracted, obj_info, container_id, numb_line)
                else:
                    pass
            except ValueError:
                pass  # Ignora valores não numéricos

        container = ft.Container(
            content=ft.Column([
                ft.Row(
                    controls=[
                        ft.ElevatedButton(
                            text="Deletar",
                            on_click=delete_container
                        ),
                        ft.Text(f"Linha: {numb_line}")
                    ]                
                )
            ] + [
                ft.Text(f"{col}: {obj_info[col].values[0]}", 
                        size=30, 
                        color=ft.colors.BLACK) for col in obj_info.columns
            ] + [
                input_field
            ] + [
                ft.Row(
                    [
                        ft.ElevatedButton(
                            text="Adicionar",
                            on_click=lambda e: add_value(e, obj_info, container_id, numb_line)
                        )
                    ] + [
                        ft.ElevatedButton(
                            text="Retirar",
                            on_click=lambda e: subtract_value(e, obj_info, container_id, numb_line)
                        )
                    ]
                )
            ],
            scroll=ft.ScrollMode.AUTO
            ),
            border=ft.border.all(1, ft.colors.BLACK),
            padding=10,
            margin=10,
            width=table_width,
            height=table_height,
            bgcolor=ft.colors.GREY,
        )

        container.data = container_id
        config.containers.append(container)
        update_display()
        ESP.enviar_mensagem((f"L{obj_info['Tag'].iloc[0]}"))

    def update_display():
        display.controls.clear()
        for container in config.containers:
            display.controls.append(container)
        page.update()

    # Configuração do sistema de busca
    def close_searchbox(e):
        searchbox.value = e.control.content.value.split(" -- ")[0]
        suggestion_list.controls.clear()
        page.update()

        handle_submit(e)

    def handle_change(e):
        if len(e.data) > 0:
            filtered_catalog = [item for item in config.catalog if e.data.lower() in item[0].lower()]
            sorted_catalog = sorted(filtered_catalog, key=lambda x: x[0])
            update_searchbox(sorted_catalog)
        else:
            suggestion_list.controls.clear()
            page.update()

    def handle_submit(e):
        find_value = searchbox.value
        obj_info, numb_line  = config.analysis(config.df, find_value)

        create_container(obj_info, numb_line)
        
        suggestion_list.controls.clear()
        searchbox.value = ""  # Limpa o texto do searchbox
        update_searchbox(config.catalog)
        page.update()

    def update_searchbox(catalog):
        if searchbox.value != "":
            suggestion_list.controls.clear()
            for i in range(len(catalog)):
                suggestion_list.controls.append(ft.Container(
                    content=ft.Text(f"{catalog[i][0]} -- {catalog[i][1]}"),
                    on_click=close_searchbox
                ))
            suggestion_list.visible = True
            suggestion_list.update()
            page.update()
        else:
            suggestion_list.visible = False
            suggestion_list.update()
            page.update()          

    def hide_suggestions(e):
        if searchbox.value == "":
            update_searchbox(config.catalog)
        else:
            pass
    
    searchbox = ft.TextField(
        label="Search",
        on_change=handle_change,
        on_submit=handle_submit,
        on_blur=hide_suggestions
    )

    suggestion_list = ft.Column(
        alignment=ft.MainAxisAlignment.START,
        height=height_window * 0.13,  # Altura máxima para 3 itens (ajuste conforme necessário)
        scroll=ft.ScrollMode.AUTO,  # Adiciona barra de rolagem
        visible= False
    )

    search_container = ft.Container(
        content=ft.Column(
            controls=[
                searchbox,
                suggestion_list
            ],
            alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.START
        ),
        alignment=ft.alignment.top_left,
        width=main_width * 0.5
    )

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
                            ft.Text(value='PAG.1', color='black', size=32),
                            search_container,
                            display,
                            ft.Row(
                                controls=[
                                    ft.ElevatedButton(text="HOME", on_click=lambda e: Main_update(0)),
                                    ft.ElevatedButton(text="Novo Parametro", on_click=lambda e: Main_update(3)),
                                    ft.ElevatedButton(text="PAG.2", on_click=lambda e: Main_update(2))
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