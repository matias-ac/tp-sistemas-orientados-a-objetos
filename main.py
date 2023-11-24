from gestionar_obra_publica import GestionarObraPublica
from modelo_orm import tablas
from constantes import COLUMNAS_ELEGIDAS, DATASET

GestionarObraPublica.conectar_db()

GestionarObraPublica.extraer_datos(DATASET, COLUMNAS_ELEGIDAS)
#print(GestionarObraPublica.ver_dataframe())

#GestionarObraPublica.limpiar_datos()
#print(GestionarObraPublica.ver_dataframe())

GestionarObraPublica.mapear_orm(tablas)