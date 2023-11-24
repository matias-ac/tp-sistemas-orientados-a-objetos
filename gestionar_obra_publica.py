import pandas as pd
import bd as base_datos
from gestionar_obra import GestionarObra
from modelo_orm import *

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
    def nueva_obra(
        cls, 
        nombre: str, 
        descripcion: str, 
        tipo_de_obra: TipoDeObra,
        entorno: Entorno,
        area_responsable: AreaResponsable,
        ubicacion: Ubicacion
        ):
            nueva_obra = Obra.nuevo_proyecto(
                nombre=nombre, 
                descripcion=descripcion,
                tipo_de_obra = tipo_de_obra,
                entorno=entorno,
                area_responsable=area_responsable,
                ubicacion=ubicacion
                )
            nueva_obra.save()

    @classmethod
    def obtener_indicadores(cls):
        raise 'ERROR: obtener_indicadores no implementado'
    
    @classmethod
    def ver_dataframe(cls):
        try:
            return cls.__df
        except:
            print('No existe el dataframe.')