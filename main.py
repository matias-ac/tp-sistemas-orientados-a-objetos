import pandas as pd

DATASET = './dataset/observatorio-de-obras-urbanas.csv'

def importar_datos_csv(archivo_csv: str):
    try:
        df = pd.read_csv(archivo_csv, sep=',')
        return df
    except FileNotFoundError as e:
        print('Error al conectar con el dataset.', e)

data = importar_datos_csv(DATASET).to_html()
print(data)

# crea un archivo json con la data importada
try:
    file = open('data.html', 'xt')
    file.write(data)
    file.close()
except FileExistsError as e:
    print('No se puede crear el archivo.', e)