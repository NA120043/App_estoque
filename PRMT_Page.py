import flet as ft
import config
def prmt_page(page: ft.Page, main_width, height_window, df, Main_update):
    input_field = ft.TextField(label="Digite um novo parametro")
    config.atualizar_variaveis(None, None, None, None, None, None, None, None)

    # Adicionar novo parametro(coluna)
    def new_column(input):

        df[input] = "-" 
        # Salvar as mudanças de volta no arquivo Excel
        df.to_excel(config.file_path, index=False)

        Main_update(3)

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
                        [
                            ft.Text(value='PARAMETROS', color='black', size=32),
                        ]+[
                            ft.Row([
                                ft.Container(
                                    border=ft.border.all(1, ft.colors.BLACK),
                                    bgcolor=ft.colors.GREY_100,
                                    content=ft.Text(f"{col}", 
                                        size=30, 
                                        color=ft.colors.BLACK,
                                        )
                                )for col in df.columns
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER
                            )
                        ]+[
                            input_field
                        ]+[
                            ft.Row(
                                [
                                    ft.ElevatedButton(text="NOVO", on_click=lambda _: new_column(input_field.value)),
                                    ft.ElevatedButton(text="VOLTAR", on_click=lambda _: Main_update(1))
                                ],
                                alignment=ft.MainAxisAlignment.CENTER
                            )
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    )
                )
            ]
        )
    )