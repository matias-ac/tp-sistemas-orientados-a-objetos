import pandas as pd
import bd as base_datos
from constantes import DATASET, COLUMNAS_ELEGIDAS
from gestionar_obra import GestionarObra

class GestionarObraPublica(GestionarObra):

    __df: pd.DataFrame

    @classmethod
    def extraer_datos(cls, archivo_csv: str, columnas_elegidas: list):
        try:
            cls.__df = pd.read_csv(archivo_csv, usecols=columnas_elegidas)
        except FileNotFoundError as e:
            print('Error al conectar con el dataset.', e)

    @classmethod
    def conectar_db(cls):
        try:
            base_datos.bd.connect()
            print(f'BD {base_datos.NOMBRE}: CONEXIÓN ESTABLECIDA.')
        except:
            print(f'BD {base_datos.NOMBRE}: CONEXIÓN FALLIDA.')

    @classmethod
    def mapear_orm(cls, tablas: list):
        try:
            base_datos.bd.create_tables(tablas)
        except:
            print('Algo falló al crear las tablas.')

    @classmethod
    def limpiar_datos(cls):
        #comuna
                # cls.__df['comuna'] = cls.__df['comuna'].str.strip().str.lower()
                # cls.__df.drop_duplicates(subset=['comuna'], inplace=True)
                # cls.__df.dropna(subset=['comuna'], inplace=True)
                # data_unique_comuna = list(cls.__df['comuna'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
               
                # print(data_unique_comuna)
        #barrio
                # cls.__df['barrio'] = cls.__df['barrio'].str.strip().str.lower()
                # #cls.__df.drop_duplicates(subset=['barrio'], inplace=True) #depende, porque despues ya traigo los elementos unico,seria al pepe
                # cls.__df.dropna(subset=['barrio'],inplace=True)
                # data_unique_comuna = list(cls.__df['barrio'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_comuna)
        # #direccion
                # cls.__df['direccion'] = cls.__df['direccion'].str.strip().str.lower()
                # #cls.__df.drop_duplicates(subset=['direccion'], inplace=True)
                # cls.__df.dropna(subset=['direccion'],inplace=True)
                # data_unique_comuna = list(cls.__df['direccion'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_comuna)
        #entorno
                # cls.__df['entorno'] = cls.__df['entorno'].str.strip().str.lower()
                # #cls.__df.drop_duplicates(subset=['entorno'], inplace=True)
                # cls.__df.dropna(subset=['entorno'],inplace=True)
                # data_unique_comuna = list(cls.__df['entorno'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_comuna)
        #etapa
                # cls.__df['etapa'] = cls.__df['etapa'].str.strip().str.lower()
                # cls.__df.drop_duplicates(subset=['etapa'], inplace=True)
                # cls.__df.dropna(subset=['etapa'],inplace=True)
                # data_unique_etapa = list(cls.__df['etapa'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_etapa)
       
        #cuit contratista
                # cls.__df['cuit_contratista'] = cls.__df['cuit_contratista'].str.strip().str.lower()
                # cls.__df.drop_duplicates(subset=['cuit_contratista'], inplace=True)
                # cls.__df.dropna(subset=['cuit_contratista'],inplace=True)
                # data_unique_cuit = list(cls.__df['cuit_contratista'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_cuit)
       
        #financiamiento
                # cls.__df['financiamiento'] = cls.__df['financiamiento'].str.strip().str.upper()
                # cls.__df.drop_duplicates(subset=['financiamiento'], inplace=True)
                # cls.__df.dropna(subset=['financiamiento'],inplace=True)
                # data_unique_financiamiento = list(cls.__df['financiamiento'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_financiamiento)


        
        # try:
        #     datos_limpios = cls.__dataframe.dropna()
        #     cls.__dataframe = datos_limpios
        #  except:
        #     print('algo falló')
        # #raise 'ERROR: limpiar_datos no implementado'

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
            return cls.__df
        except:
            print('No existe el dataframe.')



GestionarObraPublica.extraer_datos(DATASET,COLUMNAS_ELEGIDAS)
GestionarObraPublica.limpiar_datos()