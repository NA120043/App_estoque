import pandas as pd

catalog = []
file_path = ''
current_value = 0
containers = []
conatiners2 = []
catalog = []
df = pd.DataFrame()
container_count = 0
obj_info = []

def atualizar_variaveis(novo_file_path, novo_current_value, novo_containers, novo_conatiners2, novo_catalog, novo_df, 
                        novo_container_count, novo_obj_info):
    global file_path, current_value, containers, conatiners2, catalog, df, container_count, obj_info
    if novo_file_path is not None:
        file_path = novo_file_path
        df = pd.read_excel(file_path)
    if novo_current_value is not None:
        current_value = novo_current_value
    if novo_containers is not None:
        containers = novo_containers
    if novo_conatiners2 is not None:
        conatiners2 = novo_conatiners2
    if novo_catalog is not None:
        catalog = novo_catalog
    if novo_df is not None:
        df = novo_df
    if novo_container_count is not None:
        container_count = novo_container_count
    if novo_obj_info is not None:
        obj_info = novo_obj_info

# Filtro das informações
def analysis(df, value):
    results = pd.DataFrame()
    numb_line = 0
    catalog.clear()
    for i, line in df.iterrows():
        catalog.append([line.iloc[0], line.iloc[2]])
        if value in line.values:
            results = pd.concat([results, pd.DataFrame([line])], ignore_index=True)
            numb_line = i
    return results,numb_line