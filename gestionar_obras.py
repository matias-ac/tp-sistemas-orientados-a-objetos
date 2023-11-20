import pandas as pd
import bd as bd
from constantes import COLUMNAS_ELEGIDAS

class GestionarObra():

    __dataframe: pd.DataFrame

    @classmethod
    def extraer_datos(cls, archivo_csv: str):
        try:
            cls.__dataframe = pd.read_csv(archivo_csv, usecols=COLUMNAS_ELEGIDAS)
        except FileNotFoundError as e:
            print('Error al conectar con el dataset.', e)

    @classmethod
    def conectar_db(cls):
        try:
            bd.bd.connect()
            print(f'BD {bd.NOMBRE}: CONEXIÓN ESTABLECIDA.')
        except:
            print(f'BD {bd.NOMBRE}: CONEXIÓN FALLIDA.')

    @classmethod
    def mapear_orm(cls):
        # debe usar create_tables([tablas]) para crear las tablas
        # siguiendo el modelo definido en el modelo_orm
        # si en cada clase (que es una tabla) definimos un método
        # para crear esa misma tabla (esa misma clase) entonces
        # lo podemos invocar acá
        # y lo mismo para las tablas que requiera este método de mapear
        raise 'ERROR: mapear_orm no implementado'

    @classmethod
    def limpiar_datos(cls):
        # reemplazar los NaN por valores coherentes para
        # cada columna
        # por ejemplo en 'destacada' los NaN serían 'no'
        try:
            datos_limpios = cls.__dataframe.dropna()
            cls.__dataframe = datos_limpios
        except:
            print('algo falló')
        #raise 'ERROR: limpiar_datos no implementado'

    @classmethod
    def cargar_datos(cls):
        # debe persistir los datos de las obras
        # previamente deben ser limpiados
        raise 'ERROR: cargar_datos no implementado'

    @classmethod
    def nueva_obra(cls):
        raise 'ERROR: nueva_obra no implementado'

    @classmethod
    def obtener_indicadores(cls):
        raise 'ERROR: obtener_indicadores no implementado'
    
    @classmethod
    def ver_dataframe(cls):
        try:
            return cls.__dataframe
        except:
            print('No existe el dataframe.')