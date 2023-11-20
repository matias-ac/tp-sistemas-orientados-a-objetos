from gestionar_obras import GestionarObra

DATASET = './dataset/observatorio-de-obras-urbanas.csv'

GestionarObra.conectar_db()

print(GestionarObra.ver_dataframe())
GestionarObra.extraer_datos(DATASET)
print(GestionarObra.ver_dataframe())
GestionarObra.limpiar_datos()
print(GestionarObra.ver_dataframe())
GestionarObra.obtener_indicadores()