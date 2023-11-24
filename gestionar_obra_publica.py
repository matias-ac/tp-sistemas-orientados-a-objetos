import pandas as pd
import bd as base_datos
from gestionar_obra import GestionarObra
from modelo_orm import *
from constantes import BARRIOS, AREAS_RESPONSABLES, TIPOS_DE_OBRAS
# from area_responsable import AreaResponsable
# from barrio import Barrio
# from entorno import Entorno
# from ubicacion import Ubicacion
# from tipo_de_obra import TipoDeObra
# from obra import Obra

# Enlistar opciones
def mostrar_informacion(LIST, text:str):
    print('# Ingrese el numero que corresponda', text)
    for item in LIST:
        opcion = item['opcion']
        nombre = item['nombre']
        print(f'{opcion}: {nombre}')
    opcion_elegida = int(input(f'Opcion: '))
    return opcion_elegida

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
    def nueva_obra(cls):
            nombre = str(input('# Ingrese el nombre del proyecto: '))
            descripcion = str(input('# Ingrese la descripcion: '))

            barrio = mostrar_informacion(BARRIOS, 'al barrio seleccionado')
            # con el barrio ingresado, lo instanciamos (instanciamos ese registro)
            # necesitamos la instancia para vincular ese barrio a la ubicacion
            registro_barrio = Barrio.select().where(Barrio.id == barrio).first()
            direccion = str(input('# Ingrese la direccion: '))

            # con barrio y direccion creo la nueva ubicacion
            try:
                nueva_ubicacion = Ubicacion(direccion=direccion, barrio=registro_barrio)
                nueva_ubicacion.save()
            except:
                print('OPCIÓN INGRESADA NO EXISTE - INGRESAR NUEVO REGISTRO')

            area_responsable = mostrar_informacion(AREAS_RESPONSABLES, 'al area responsable')
            # con el area ingresada, la instanciamos (instanciamos ese registro)
            registro_area = AreaResponsable.select().where(AreaResponsable.id == area_responsable).first()

            tipo_de_obra = mostrar_informacion(TIPOS_DE_OBRAS, 'al tipo de obra')
            # con la opción elegida, instanciamos el registro relacionado
            registro_tipo_de_obra = TipoDeObra.select().where(TipoDeObra.id == tipo_de_obra).first()

            entorno = Entorno.select().where(Entorno.id == 1).first()

            nueva_obra = Obra.nuevo_proyecto(
                nombre=nombre, 
                descripcion=descripcion,
                tipo_de_obra = tipo_de_obra,
                entorno=entorno,
                area_responsable=area_responsable,
                ubicacion=nueva_ubicacion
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