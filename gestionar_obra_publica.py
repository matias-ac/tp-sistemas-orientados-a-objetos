import sqlite3
import pandas as pd
import bd as base_datos
from constantes import DATASET, COLUMNAS_ELEGIDAS
from gestionar_obra import GestionarObra
from comuna import Comuna
from entorno import Entorno
from etapa import Etapa
from tipo_de_obra import TipoDeObra
from area_responsable import AreaResponsable
from tipo_de_contratacion import TipoDeContratacion
from tipo_de_financiamiento import TipoDeFinanciamiento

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
        # columnas_limpiar=COLUMNAS_ELEGIDAS
        # for columna in columnas_limpiar:
        #     cls.__df[columna] = cls.__df[columna].str.strip().str.lower()
        #     cls.__df.drop_duplicates(subset=[columna], inplace=True)
        #     cls.__df.dropna(subset=[columna], inplace=True)
        #     data_unique = list(cls.__df[columna].unique())
        #     print(f"Columna: {columna}")
        #     print(cls.__df.head())
        #     print(cls.__df.count())
        #     print(data_unique)
        #     print("------")

        #comuna
                # cls.__df['comuna'] = cls.__df['comuna'].str.strip().str.lower()
                # cls.__df.drop_duplicates(subset=['comuna'], inplace=True)
                # cls.__df.dropna(subset=['comuna'], inplace=True)
                # data_unique_comuna = list(cls.__df['comuna'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_comuna)

        #barrio
                # cls.__df['barrio'] = cls.__df['barrio'].str.strip().str.upper()
                # #cls.__df.drop_duplicates(subset=['barrio'], inplace=True) #depende, porque despues ya traigo los elementos unico,seria al pepe
                # cls.__df.dropna(subset=['barrio'],inplace=True)
                # data_unique_barrio = list(cls.__df['barrio'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_barrio)
        
        # #direccion
                # cls.__df['direccion'] = cls.__df['direccion'].str.strip().str.lower()
                # #cls.__df.drop_duplicates(subset=['direccion'], inplace=True)
                # cls.__df.dropna(subset=['direccion'],inplace=True)
                # data_unique_direccion = list(cls.__df['direccion'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_direccion)
        
        #entorno
                # cls.__df['entorno'] = cls.__df['entorno'].str.strip().str.upper()
                # cls.__df.drop_duplicates(subset=['entorno'], inplace=True)
                # cls.__df.dropna(subset=['entorno'],inplace=True)
                # data_unique_entorno = list(cls.__df['entorno'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_entorno)
        
        #etapa
                # cls.__df['etapa'] = cls.__df['etapa'].str.strip().str.upper()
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
       
        #tipo contratacion
                # cls.__df['contratacion_tipo'] = cls.__df['contratacion_tipo'].str.strip().str.upper()
                # cls.__df.drop_duplicates(subset=['contratacion_tipo'], inplace=True)
                # cls.__df.dropna(subset=['contratacion_tipo'],inplace=True)
                # data_unique_contratacion = list(cls.__df['contratacion_tipo'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_contratacion)

        #tipo obra
                # cls.__df['tipo'] = cls.__df['tipo'].str.strip().str.upper()
                # cls.__df.drop_duplicates(subset=['tipo'], inplace=True)
                # cls.__df.dropna(subset=['tipo'],inplace=True)
                # data_unique_tipo = list(cls.__df['tipo'].unique())
                # # print(cls.__df.head())
                # # print(cls.__df.count())
                # print(data_unique_tipo)
        
        #area_responsable
                # cls.__df['area_responsable'] = cls.__df['area_responsable'].str.strip().str.upper()
                # cls.__df.drop_duplicates(subset=['area_responsable'], inplace=True)
                # cls.__df.dropna(subset=['area_responsable'],inplace=True)
                # data_unique_area_responsable = list(cls.__df['area_responsable'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_area_responsable)
        
        #descripcion
                # cls.__df['descripcion'] = cls.__df['descripcion'].str.strip().str.lower()
                # cls.__df.drop_duplicates(subset=['descripcion'], inplace=True)
                # cls.__df.dropna(subset=['descripcion'],inplace=True)
                # data_unique_descripcion = list(cls.__df['descripcion'].unique())
                # # print(cls.__df.head())
                # # print(cls.__df.count())
                # print(data_unique_descripcion)
        


        #monto_contrato
                # cls.__df['monto_contrato'] = cls.__df['monto_contrato'].str.strip().str.lower()
                # cls.__df.drop_duplicates(subset=['monto_contrato'], inplace=True)
                # cls.__df.dropna(subset=['monto_contrato'],inplace=True)
                # data_unique_monto_contrato = list(cls.__df['monto_contrato'].unique())
                # # print(cls.__df.head())
                # # print(cls.__df.count())
                # print(data_unique_monto_contrato)


        #fecha_inicio
                # cls.__df['fecha_inicio'] = cls.__df['fecha_inicio'].str.strip()
                # cls.__df.drop_duplicates(subset=['fecha_inicio'], inplace=True)
                # cls.__df.dropna(subset=['fecha_inicio'],inplace=True)
                # data_unique_fecha_inicio = list(cls.__df['fecha_inicio'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_fecha_inicio)



        #fecha_fin_inicial
                # cls.__df['fecha_fin_inicial'] = cls.__df['fecha_fin_inicial'].str.strip()
                # cls.__df.drop_duplicates(subset=['fecha_fin_inicial'], inplace=True)
                # cls.__df.dropna(subset=['fecha_fin_inicial'],inplace=True)
                # data_unique_tipo = list(cls.__df['fecha_fin_inicial'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_tipo)

        #plazo_meses
                # cls.__df['plazo_meses'] = cls.__df['plazo_meses'].str.strip()
                # cls.__df.drop_duplicates(subset=['plazo_meses'], inplace=True)
                # cls.__df.dropna(subset=['plazo_meses'],inplace=True)
                # data_unique_plazo_meses = list(cls.__df['plazo_meses'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_plazo_meses)


        #porcentaje_avance
                # cls.__df['porcentaje_avance'] = cls.__df['porcentaje_avance'].str.rstrip('%') #elimino ese signo los que ya tienen, para que despues no se repita
                # cls.__df['porcentaje_avance'] = cls.__df['porcentaje_avance'].str.strip()+ '%' # le asigno ese signo a todos
                # cls.__df.drop_duplicates(subset=['porcentaje_avance'], inplace=True)
                # cls.__df.dropna(subset=['porcentaje_avance'],inplace=True)
                # data_unique_porcentaje_avance = list(cls.__df['porcentaje_avance'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_porcentaje_avance)

        #licitacion_oferta_empresa
                # cls.__df['licitacion_oferta_empresa'] = cls.__df['licitacion_oferta_empresa'].str.strip().str.upper()
                # cls.__df.drop_duplicates(subset=['licitacion_oferta_empresa'], inplace=True)
                # cls.__df.dropna(subset=['licitacion_oferta_empresa'],inplace=True)
                # data_unique_licitacion_oferta_empresa = list(cls.__df['licitacion_oferta_empresa'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_licitacion_oferta_empresa)


        #licitacion_anio
                # cls.__df['licitacion_anio'] = cls.__df['licitacion_anio'].str.strip()
                # cls.__df.drop_duplicates(subset=['licitacion_anio'], inplace=True)
                # cls.__df.dropna(subset=['licitacion_anio'],inplace=True)
                # data_unique_licitacion_anio= list(cls.__df['licitacion_anio'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_licitacion_anio)


        #mano_obra
                # cls.__df['mano_obra'] = cls.__df['mano_obra'].str.strip()
                # cls.__df.drop_duplicates(subset=['mano_obra'], inplace=True)
                # cls.__df.dropna(subset=['mano_obra'],inplace=True)
                # data_unique_mano_obra = list(cls.__df['mano_obra'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_mano_obra)

        #destacada
                # cls.__df['destacada'] = cls.__df['destacada'].str.strip()
                # cls.__df.drop_duplicates(subset=['destacada'], inplace=True)
                # cls.__df.dropna(subset=['destacada'],inplace=True)
                # data_unique_destacada = list(cls.__df['destacada'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_destacada)

        #expediente-numero 
                # cls.__df['expediente-numero'] = cls.__df['expediente-numero'].str.strip()
                # cls.__df.drop_duplicates(subset=['expediente-numero'], inplace=True)
                # cls.__df.dropna(subset=['expediente-numero'],inplace=True)
                # data_unique_expediente_numero  = list(cls.__df['expediente-numero'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_expediente_numero)

        #financiamiento
                # cls.__df['financiamiento'] = cls.__df['financiamiento'].str.strip().str.upper()
                # cls.__df.drop_duplicates(subset=['financiamiento'], inplace=True)
                # cls.__df.dropna(subset=['financiamiento'],inplace=True)
                # data_unique_financiamiento = list(cls.__df['financiamiento'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_financiamiento)
        
        #licitacion_oferta_empresa
                cls.__df['licitacion_oferta_empresa'] = cls.__df['licitacion_oferta_empresa'].str.strip().str.upper()
                cls.__df.drop_duplicates(subset=['licitacion_oferta_empresa'], inplace=True)
                cls.__df.dropna(subset=['licitacion_oferta_empresa'],inplace=True)
                data_unique_financiamiento = list(cls.__df['licitacion_oferta_empresa'].unique())
                print(cls.__df.head())
                print(cls.__df.count())
                print(data_unique_financiamiento)

         #try:
        #     datos_limpios = cls.__dataframe.dropna()
        #     cls.__dataframe = datos_limpios
        #  except:
        #     print('algo falló')
         #raise 'ERROR: limpiar_datos no implementado'
       #pass


    @classmethod
    def cargar_datos(cls):
        # debe persistir los datos de las obras
        # previamente deben ser limpiados

        #Comunas 
            # data_unique_comuna = list(cls.__df['comuna'].unique())
            # print(data_unique_comuna)
            # for elem in data_unique_comuna:
            #    print("Elemento:", elem)
            #    try:
            #     Comuna.create(numero=elem)
            #    except IntegrityError as e:
            #     print("Error al insertar un nuevo registro en la tabla tipos_comunas.", e)
            # print("Se han persistido los tipos de transporte en la BD.")

        #entorno
            # data_unique_tipoFinanciamiento = list(cls.__df['entorno'].unique())
            # print(data_unique_tipoFinanciamiento)
            # for elem in data_unique_tipoFinanciamiento:
            #    print("Elemento:", elem)
            #    try:
            #     Entorno.create(nombre=elem)
            #    except sqlite3.IntegrityError as e:
            #     print("Error al insertar un nuevo registro en la tabla tipo_Entorno.", e)
            # print("Se han persistido los tipos de transporte en la BD.")
        
        #Etapas 
            # data_unique_Etapa = list(cls.__df['etapa'].unique())
            # print(data_unique_Etapa)
            # for elem in data_unique_Etapa:
            #    print("Elemento:", elem)
            #    try:
            #     Etapa.create(nombre=elem)
            #    except sqlite3.IntegrityError as e:
            #     print("Error al insertar un nuevo registro en la tabla tipos_etapas.", e)
            # print("Se han persistido los tipos de transporte en la BD.")    
        
        #Tipo de Obra
            # data_unique_tipo = list(cls.__df['tipo'].unique())
            # print(data_unique_tipo)
            # for elem in data_unique_tipo:
            #    print("Elemento:", elem)
            #    try:
            #     TipoDeObra.create(nombre=elem)
            #    except sqlite3.IntegrityError  as e:
            #     print("Error al insertar un nuevo registro en la tabla tipos_transporte.", e)
            # print("Se han persistido los tipos de transporte en la BD.")
        
        #Area responsable
            # data_unique_AreaResponsable = list(cls.__df['area_responsable'].unique())
            # print(data_unique_AreaResponsable)
            # for elem in data_unique_AreaResponsable:
            #    print("Elemento:", elem)
            #    try:
            #     AreaResponsable.create(nombre=elem)
            #    except sqlite3.IntegrityError as e:
            #     print("Error al insertar un nuevo registro en la tabla tipos_transporte.", e)
            # print("Se han persistido los tipos de transporte en la BD.")
        
        #Tipo de Contratacion 
            # data_unique_tipoContraracion = list(cls.__df['contratacion_tipo'].unique())
            # print(data_unique_tipoContraracion)
            # for elem in data_unique_tipoContraracion:
            #    print("Elemento:", elem)
            #    try:
            #     TipoDeContratacion.create(nombre=elem)
            #    except sqlite3.IntegrityError as e:
            #     print("Error al insertar un nuevo registro en la tabla tipos_transporte.", e)
            # print("Se han persistido los tipos de transporte en la BD.")
        
        #Tipo de Financiamiento 
            # data_unique_tipoFinanciamiento = list(cls.__df['financiamiento'].unique())
            # print(data_unique_tipoFinanciamiento)
            # for elem in data_unique_tipoFinanciamiento:
            #    print("Elemento:", elem)
            #    try:
            #     TipoDeFinanciamiento.create(nombre=elem)
            #    except sqlite3.IntegrityError as e:
            #     print("Error al insertar un nuevo registro en la tabla tipos_financimaiento.", e)
            # print("Se han persistido los tipos de transporte en la BD.")

            


        #raise 'ERROR: cargar_datos no implementado'
        pass
    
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


GestionarObraPublica()
GestionarObraPublica.extraer_datos(DATASET,COLUMNAS_ELEGIDAS)
GestionarObraPublica.limpiar_datos()
GestionarObraPublica.cargar_datos()