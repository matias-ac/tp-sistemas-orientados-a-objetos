import sqlite3
import pandas as pd
import bd as base_datos
from constantes import *
from gestionar_obra import GestionarObra
from comuna import Comuna
from entorno import Entorno
from etapa import Etapa
from tipo_de_obra import TipoDeObra
from area_responsable import AreaResponsable
from tipo_de_contratacion import TipoDeContratacion
from tipo_de_financiamiento import TipoDeFinanciamiento
from barrio import Barrio
from ubicacion import Ubicacion
from licitacion import Licitacion
from empresa import Empresa
from adjudicacion import Adjudicacion
from obra import *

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
                # cls.__df['barrio'] = cls.__df['barrio']
                # cls.__df.drop_duplicates(subset=['barrio'], inplace=True) #depende, porque despues ya traigo los elementos unico,seria al pepe
                # cls.__df.dropna(subset=['barrio'],inplace=True)
                # data_unique_barrio = list(cls.__df['barrio'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_barrio)
        
        # #direccion
                # cls.__df['direccion'] = cls.__df['direccion'].str.strip().str.lower()
                # cls.__df.drop_duplicates(subset=['direccion'], inplace=True)
                # cls.__df.dropna(subset=['direccion'],inplace=True)
                # data_unique_direccion = list(cls.__df['direccion'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_direccion)
        
        #entorno
                # cls.__df.drop_duplicates(subset=['entorno'], inplace=True)
                # cls.__df.dropna(subset=['entorno'],inplace=True)
                # data_unique_entorno = list(cls.__df['entorno'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_entorno)
        
        #etapa
                # cls.__df.drop_duplicates(subset=['etapa'], inplace=True)
                # cls.__df.dropna(subset=['etapa'],inplace=True)
                # data_unique_etapa = list(cls.__df['etapa'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_etapa)
       
        #cuit contratista
                # cls.__df.drop_duplicates(subset=['cuit_contratista'], inplace=True)
                # cls.__df.dropna(subset=['cuit_contratista'],inplace=True)
                # data_unique_cuit = list(cls.__df['cuit_contratista'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_cuit)

        #licitacion_oferta_empresa
                # cls.__df.drop_duplicates(subset=['licitacion_oferta_empresa'], inplace=True)
                # cls.__df.dropna(subset=['licitacion_oferta_empresa'],inplace=True)
                # data_unique_licitacion_oferta_empresa = list(cls.__df['licitacion_oferta_empresa'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_licitacion_oferta_empresa)
       
        #tipo contratacion
                # cls.__df['contratacion_tipo'] = cls.__df['contratacion_tipo']
                # cls.__df.drop_duplicates(subset=['contratacion_tipo'], inplace=True)
                # cls.__df.dropna(subset=['contratacion_tipo'],inplace=True)
                # data_unique_contratacion = list(cls.__df['contratacion_tipo'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_contratacion)

        #tipo obra

                # cls.__df.drop_duplicates(subset=['tipo'], inplace=True)
                # cls.__df.dropna(subset=['tipo'],inplace=True)
                # data_unique_tipo = list(cls.__df['tipo'].unique())
                # # print(cls.__df.head())
                # # print(cls.__df.count())
                # print(data_unique_tipo)

        # #destacada

                # cls.__df.dropna(subset=['destacada'],inplace=True)
                # data_unique_tipo = list(cls.__df['destacada'])
                # # print(cls.__df.head())
                # # print(cls.__df.count())
                # print(data_unique_tipo)


        # #nombre

  
        #         cls.__df.dropna(subset=['nombre'],inplace=True)
        #         data_unique_tipo = list(cls.__df['nombre'])
        #         # print(cls.__df.head())
        #         # print(cls.__df.count())
        #         print(data_unique_tipo)
        
        
        # #descripcion
            
        #         cls.__df.dropna(subset=['descripcion'],inplace=True)
        #         data_unique_descripcion = list(cls.__df['descripcion'])
        #         # print(cls.__df.head())
        #         # print(cls.__df.count())
        #         print(data_unique_descripcion)
        
        # # #fecha_inicio
            
        #         cls.__df.dropna(subset=['fecha_inicio'],inplace=True)
        #         data_unique_fecha_inicio = list(cls.__df['fecha_inicio'])
        #         print(cls.__df.head())
        #         print(cls.__df.count())
        #         print(data_unique_fecha_inicio)



        # # #fecha_fin_inicial
          

        #         cls.__df.dropna(subset=['fecha_fin_inicial'],inplace=True)
        #         data_unique_tipo = list(cls.__df['fecha_fin_inicial'])
        #         print(cls.__df.head())
        #         print(cls.__df.count())
        #         print(data_unique_tipo)

        # # #plazo_meses
         

        #         cls.__df.dropna(subset=['plazo_meses'],inplace=True)
        #         data_unique_plazo_meses = list(cls.__df['plazo_meses'])
        #         print(cls.__df.head())
        #         print(cls.__df.count())
        #         print(data_unique_plazo_meses)


        # # #porcentaje_avance
    

        #         cls.__df.dropna(subset=['porcentaje_avance'],inplace=True)
        #         data_unique_porcentaje_avance = list(cls.__df['porcentaje_avance'])
        #         print(cls.__df.head())
        #         print(cls.__df.count())
        #         print(data_unique_porcentaje_avance)

        # #mano_obra
    
                cls.__df['mano_obra'].fillna('NULL', inplace=True)
                data_unique_mano_obra = list(cls.__df['mano_obra'])
                print(cls.__df.head())
                print(cls.__df.count())
                print(data_unique_mano_obra)

        







        
        #area_responsable
                # cls.__df.drop_duplicates(subset=['area_responsable'], inplace=True)
                # cls.__df.dropna(subset=['area_responsable'],inplace=True)
                # data_unique_area_responsable = list(cls.__df['area_responsable'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_area_responsable)
        
       
        


        #monto_contrato

        #         cls.__df.drop_duplicates(subset=['monto_contrato'], inplace=True)
        #         cls.__df.dropna(subset=['monto_contrato'],inplace=True)
        #         data_unique_monto_contrato = list(cls.__df['monto_contrato'].unique())
        #         print(cls.__df.head())
        #         print(cls.__df.count())
        #         print(data_unique_monto_contrato)

        # #expediente-numero 
        #         cls.__df.drop_duplicates(subset=['expediente-numero'], inplace=True)
        #         cls.__df.dropna(subset=['expediente-numero'],inplace=True)
        #         data_unique_expediente_numero  = list(cls.__df['expediente-numero'].unique())
        #         print(cls.__df.head())
        #         print(cls.__df.count())
        #         print(data_unique_expediente_numero)




        #licitacion_anio y nro_contratacion
                # cls.__df['licitacion_anio'] = cls.__df['licitacion_anio']
                # cls.__df['nro_contratacion'] = cls.__df['nro_contratacion']
                # cls.__df.drop_duplicates(subset=['licitacion_anio', 'nro_contratacion'], inplace=True)
                # cls.__df.dropna(subset=['licitacion_anio', 'nro_contratacion'], inplace=True)
                # data_unique_licitacion_anio = list(cls.__df['licitacion_anio'].unique())
                # data_unique_nro_contratacion = list(cls.__df['nro_contratacion'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_licitacion_anio)
                # print(data_unique_nro_contratacion)


  

        #destacada
   
                # cls.__df.drop_duplicates(subset=['destacada'], inplace=True)
                # cls.__df.dropna(subset=['destacada'],inplace=True)
                # data_unique_destacada = list(cls.__df['destacada'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_destacada)

     

        #financiamiento
                # cls.__df.drop_duplicates(subset=['financiamiento'], inplace=True)
                # cls.__df.dropna(subset=['financiamiento'],inplace=True)
                # data_unique_financiamiento = list(cls.__df['financiamiento'].unique())
                # print(cls.__df.head())
                # print(cls.__df.count())
                # print(data_unique_financiamiento)
        
        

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
        #     data_unique_tipoFinanciamiento = list(cls.__df['entorno'].unique())
        #     print(data_unique_tipoFinanciamiento)
        #     for elem in data_unique_tipoFinanciamiento:
        #        print("Elemento:", elem)
        #        try:
        #         Entorno.create(nombre=elem)
        #        except sqlite3.IntegrityError as e:
        #         print("Error al insertar un nuevo registro en la tabla tipo_Entorno.", e)
        #     print("Se han persistido los tipos de transporte en la BD.")
        
        #Etapas 
        #     data_unique_Etapa = list(cls.__df['etapa'].unique())
        #     print(data_unique_Etapa)
        #     for elem in data_unique_Etapa:
        #        print("Elemento:", elem)
        #        try:
        #         Etapa.create(nombre=elem)
        #        except sqlite3.IntegrityError as e:
        #         print("Error al insertar un nuevo registro en la tabla tipos_etapas.", e)
        #     print("Se han persistido los tipos de transporte en la BD.")    
        
        #Tipo de Obra
        #     data_unique_tipo = list(cls.__df['tipo'].unique())
        #     print(data_unique_tipo)
        #     for elem in data_unique_tipo:
        #        print("Elemento:", elem)
        #        try:
        #         TipoDeObra.create(nombre=elem)
        #        except sqlite3.IntegrityError  as e:
        #         print("Error al insertar un nuevo registro en la tabla tipos_transporte.", e)
        #     print("Se han persistido los tipos de transporte en la BD.")
        
        #Area responsable
        #     data_unique_AreaResponsable = list(cls.__df['area_responsable'].unique())
        #     print(data_unique_AreaResponsable)
        #     for elem in data_unique_AreaResponsable:
        #        print("Elemento:", elem)
        #        try:
        #         AreaResponsable.create(nombre=elem)
        #        except sqlite3.IntegrityError as e:
        #         print("Error al insertar un nuevo registro en la tabla tipos_transporte.", e)
        #     print("Se han persistido los tipos de transporte en la BD.")
        
        #Tipo de Contratacion 
        #     data_unique_tipoContraracion = list(cls.__df['contratacion_tipo'].unique())
        #     print(data_unique_tipoContraracion)
        #     for elem in data_unique_tipoContraracion:
        #        print("Elemento:", elem)
        #        try:
        #         TipoDeContratacion.create(nombre=elem)
        #        except sqlite3.IntegrityError as e:
        #         print("Error al insertar un nuevo registro en la tabla tipos_transporte.", e)
        #     print("Se han persistido los tipos de transporte en la BD.")
        
        #Tipo de Financiamiento 
        #     data_unique_tipoFinanciamiento = list(cls.__df['financiamiento'].unique())
        #     print(data_unique_tipoFinanciamiento)
        #     for elem in data_unique_tipoFinanciamiento:
        #        print("Elemento:", elem)
        #        try:
        #         TipoDeFinanciamiento.create(nombre=elem)
        #        except sqlite3.IntegrityError as e:
        #         print("Error al insertar un nuevo registro en la tabla tipos_financimaiento.", e)
        #     print("Se han persistido los tipos de transporte en la BD.")

        #Barrios
        #     data_unique_barrios = list(cls.__df['barrio'].unique())
        #     for elem in data_unique_barrios:
        #         print("Elemento:", elem)
        #         # Obtener el primer número de comuna asociado al barrio
        #         comuna_numero = cls.__df.loc[cls.__df['barrio'] == elem, 'comuna'].iloc[0]
        #         try:
        #             # Buscar la comuna en la tabla Comunas
        #             comunas = Comuna.get(Comuna.numero == comuna_numero)
        #             # Crear un nuevo registro en la tabla Barrios con la comuna asociada
        #             Barrio.create(nombre=elem, comuna=comunas)
        #             print(f"Se ha insertado el barrio {elem} en la tabla Barrios.")
        #         except Comuna.DoesNotExist:
        #             print(f"No se encontró la comuna con el número {comuna_numero} en la tabla Comunas.")
        #         except sqlite3.IntegrityError as e:
        #             print(f"Error al insertar el barrio {elem} en la tabla Barrios. {e}")
        
        #direccion
        #     data_unique_direccion = list(cls.__df['direccion'].unique())
        #     for elem in data_unique_direccion:
        #         print("Elemento:", elem)
        #         # Obtener el primer número de barrio asociado a la direccion
        #         direccion_numero = cls.__df.loc[cls.__df['direccion'] == elem, 'barrio'].iloc[0]
                # try:
                #     # Buscar el barrio en la tabla Barrios
                #     barrios = Barrio.get(Barrio.nombre == direccion_numero)
                #     # Crear un nuevo registro en la tabla Barrios con la comuna asociada
                #     Ubicacion.create(direccion=elem, barrio=barrios)
                #     print(f"Se ha insertado el barrio {elem} en la tabla Barrios.")
                # except Barrio.DoesNotExist:
                #     print(f"No se encontró al barrio {direccion_numero} en la tabla Barrios.")
                # except sqlite3.IntegrityError as e:
                #     print(f"Error al insertar el barrio {elem} en la tabla Barrios. {e}")
        
        
        # #licitaciones
        # data_unique_licitacion = cls.__df[['licitacion_anio', 'nro_contratacion']].drop_duplicates()
        # for index, row in data_unique_licitacion.iterrows():
        #         licitacion_anio = row['licitacion_anio']
        #         nro_contratacion = row['nro_contratacion']
        #         print(f"Licitación año: {licitacion_anio}, Nro contratación: {nro_contratacion}")
        #         try:
        #                 # Obtener el primer numero de TipoDeContratacion asociado a 'licitacion_anio' y 'nro_contratacion'
        #                 filtro_licitacion = (cls.__df['licitacion_anio'] == licitacion_anio) & (cls.__df['nro_contratacion'] == nro_contratacion)
        #                 if not cls.__df.loc[filtro_licitacion, 'contratacion_tipo'].empty:
        #                         primer_numero_contratacion = cls.__df.loc[filtro_licitacion, 'contratacion_tipo'].iloc[0]
        #                         try:
        #                                 # Buscar el Tipo de Contratación en la tabla TipoDeContratacion
        #                                 tipo_contratacion = TipoDeContratacion.get(TipoDeContratacion.nombre == primer_numero_contratacion)

        #                                 # Crear un nuevo registro en la tabla Licitacion con el tipo_contratacion asociado
        #                                 Licitacion.create(
        #                                         tipo_contratacion=tipo_contratacion,
        #                                         nro_contratacion=nro_contratacion,
        #                                         anio=licitacion_anio
        #                                         )
                                          
        #                                 print(f"Para Licitación Anio: {licitacion_anio}, Nro de Contratación: {nro_contratacion}, se ha creado una nueva instancia de Licitacion.")
                                                
        #                         except TipoDeContratacion.DoesNotExist:
        #                                         print(f"No se encontró el tipo de contratación: {primer_numero_contratacion}")
        #                         except sqlite3.IntegrityError as e:
        #                                         print(f"Error al insertar una nueva licitación en la tabla licitaciones. {e}")
        #                         else:
        #                                         print("El DataFrame después de aplicar el filtro está vacío. No se puede acceder al primer elemento.")

        #         except Licitacion.DoesNotExist:
        #                         print("Error: No se encontró la licitación con el año y número de contratación proporcionados.")

        #         print("Se han persistido los datos en la BD.")
                                        
       



        #       for index, row in data_unique_licitacion.iterrows():
        #                 licitacion_anio = row['licitacion_anio']
        #                 nro_contratacion = row['nro_contratacion']
              
        #                 # Obtener el primer numero de TipoDeContratacion asociado a 'licitacion_anio' y 'nro_contratacion'
        #                 filtro_licitacion = (cls.__df['licitacion_anio'] == licitacion_anio) & (cls.__df['nro_contratacion'] == nro_contratacion)
        #                 if not cls.__df.loc[filtro_licitacion].empty:
        #                         primer_numero_contratacion = cls.__df.loc[filtro_licitacion, 'contratacion_tipo'].iloc[0]
        #                         try:
        #                                 # Buscar el Tipo de Contratación en la tabla TipoDeContratacion
        #                                 tipo_contratacion = TipoDeContratacion.get(TipoDeContratacion.nombre == primer_numero_contratacion)

        #                                 # # Crear un nuevo registro en la tabla Licitacion con el tipo_contratacion asociada
        #                                 Licitacion.create(
        #                                         tipo_contratacion=tipo_contratacion,
        #                                         nro_contratacion=nro_contratacion,
        #                                         anio=licitacion_anio
        #                                 )
                                        
        #                                 print(f"Para Licitación Anio: {licitacion_anio}, Nro de Contratación: {nro_contratacion}, se ha creado una nueva instancia de Licitacion.")
                                        
        #                         except TipoDeContratacion.DoesNotExist:
        #                                 print(f"No se encontró el tipo de contratación: {primer_numero_contratacion}")
        #                         except sqlite3.IntegrityError as e:
        #                                 print(f"Error al insertar una nueva licitación en la tabla licitaciones. {e}")
                                        
        #                 else:
        #                         print(f"No hay datos para Licitación Anio: {licitacion_anio}, Nro de Contratación: {nro_contratacion}")
                  
     
        #empresas
                # data_unique_cuit = list(cls.__df['cuit_contratista'].unique())
                # data_unique_razon_social = list(cls.__df['licitacion_oferta_empresa'].unique())
                # for cuit, razon_social in zip(data_unique_cuit, data_unique_razon_social):
                #         print(f"Cuit: {cuit}, Razon Social: {razon_social}")
                #         try:
                #               Empresa.create(cuit=cuit, razon_social=razon_social) 
                #         except sqlite3.IntegrityError as e:
                #               print("Error al insertar un nuevo registro en la tabla Empresas.", e)            
                # print("Se han persistido los tipos de transporte en la BD.")                        
       
        
        #adjudicaciones
        # data_unique_monto_contrato = list(cls.__df['monto_contrato'].unique())
        # data_unique_expediente_numero = list(cls.__df['expediente-numero'].unique())

        # for monto_contratos, expediente_numeros in zip(data_unique_monto_contrato, data_unique_expediente_numero):
        #         print(f"Monto Contrato: {monto_contratos}, Expediente Numero: {expediente_numeros}")

        #         try:
        #                 # Obtener el primer numero de empresa_id asociado a 'monto_contrato' y 'expediente_numero'
        #                 empresa_cuit = cls.__df.loc[(cls.__df['monto_contrato'] == monto_contratos) & (cls.__df['expediente-numero'] == expediente_numeros), 'cuit_contratista'].iloc[0]

        #                 # Verificar que el CUIT sea válido
        #                 if pd.notna(empresa_cuit):
        #                         empresas = Empresa.get(Empresa.cuit == empresa_cuit)

        #                         # Obtener el primer numero de licitacion_id asociado a 'monto_contrato' y 'expediente_numero'
        #                         licitacion_anio = cls.__df.loc[(cls.__df['monto_contrato'] == monto_contratos) & (cls.__df['expediente-numero'] == expediente_numeros), 'licitacion_anio'].iloc[0]
        #                         nro_contratacion = cls.__df.loc[(cls.__df['monto_contrato'] == monto_contratos) & (cls.__df['expediente-numero'] == expediente_numeros), 'nro_contratacion'].iloc[0]

        #                         try:
        #                                 licitaciones = Licitacion.get(Licitacion.anio == licitacion_anio, Licitacion.nro_contratacion == nro_contratacion)

        #                                 # Crear un nuevo registro en la tabla Adjudicacion
        #                                 Adjudicacion.create(
        #                                 monto_contrato=monto_contratos,
        #                                 empresa=empresas,
        #                                 licitacion=licitaciones,
        #                                 expediente_numero=expediente_numeros
        #                                 )

        #                                 print("Se ha creado una nueva instancia de Adjudicacion.")
        #                         except Licitacion.DoesNotExist:
        #                                 print(f"No se encontró la licitación con el año {licitacion_anio} y el número de contratación {nro_contratacion}.")
        #                         except sqlite3.IntegrityError as e:
        #                                 print("Error al insertar un nuevo registro en la tabla Adjudicacion.", e)
        #                         else:
        #                                 print("Error: CUIT no válido.")
        #         except sqlite3.IntegrityError as e:
        #                         print("Error al insertar un nuevo registro en la tabla Adjudicacion.", e)

        #         print("Se han persistido los datos en la BD.")

        #obra
       for index, row in cls.__df.iterrows():
                try:
                        # Obtener o crear instancias de las tablas secundarias relacionadas
                        tipo_de_obra, _ = TipoDeObra.get_or_create(nombre=row['tipo'])
                        entorno, _ = Entorno.get_or_create(nombre=row['entorno'])
                        area_responsable, _ = AreaResponsable.get_or_create(nombre=row['area_responsable'])
                        etapa, _ = Etapa.get_or_create(nombre=row['etapa'])

                        # para Adjudicacion
                        expediente_numero = row['expediente-numero']
                        monto_contratos = row['monto_contrato']
                        try:
                                monto_contrato = float(monto_contratos.replace('.', '').replace('$', '').replace(',', '')) if pd.notna(monto_contratos) else None
                        except ValueError:
                                print(f"Error: No se puede convertir '{monto_contratos}' a un número.")
                                continue

                        cuit_empresa = row['cuit_contratista']
                        licitacion_anio = row['licitacion_anio']
                        nro_contratacion = row['nro_contratacion']
                        print(f"Índice: {index}, Año de licitación: {licitacion_anio}, Número de contratación: {nro_contratacion}")

                        # Obtener el primer número de licitacion_id asociado a 'monto_contrato' y 'expediente_numero'
                        try:
                                licitacion_anio = cls.__df.loc[(cls.__df['monto_contrato'] == monto_contratos) & (cls.__df['expediente-numero'] == expediente_numero), 'licitacion_anio'].iloc[0]
                                nro_contratacion = cls.__df.loc[(cls.__df['monto_contrato'] == monto_contratos) & (cls.__df['expediente-numero'] == expediente_numero), 'nro_contratacion'].iloc[0]
                        except IndexError:
                                print(f"Error: No se encontró licitación para el índice {index}")
                                continue

                        try:
                                nro_licitaciones = Licitacion.get(Licitacion.anio == licitacion_anio, Licitacion.nro_contratacion == nro_contratacion)

                                if pd.notna(expediente_numero) and pd.notna(cuit_empresa):
                                        # Obtener o crear instancia de Adjudicacion con licitacion_id
                                        adjudicacion, _ = Adjudicacion.get_or_create(
                                        expediente_numero=expediente_numero,
                                        monto_contrato=monto_contrato,
                                        empresa=cuit_empresa,
                                        licitacion=nro_licitaciones
                                        )

                                        financiamiento, created = TipoDeFinanciamiento.get_or_create(nombre=row['financiamiento'])

                                        # para ubicación
                                        numero_direccion = row['direccion']
                                        nombre_barrio = row['barrio']
                                        ubicacion, _ = Ubicacion.get_or_create(direccion=numero_direccion, barrio=nombre_barrio)

                                        # Validar existencia de registros relacionados
                                        if not tipo_de_obra or not entorno or not area_responsable or not etapa or not ubicacion or not adjudicacion or not financiamiento:
                                                print("Error: Al menos una instancia relacionada no existe.")
                                                continue

                                        # Crear un nuevo registro en la tabla Obra
                                        Obra.create(
                                        nombre=row['nombre'],
                                        descripcion=row['descripcion'],
                                        mano_obra=row['mano_obra'],
                                        porcentaje_avance=row['porcentaje_avance'],
                                        destacada=row['destacada'],
                                        tipo_de_obra=tipo_de_obra,
                                        fecha_inicio=row['fecha_inicio'],
                                        fecha_fin_inicial=row['fecha_fin_inicial'],
                                        plazo_meses=row['plazo_meses'],
                                        entorno=entorno,
                                        area_responsable=area_responsable,
                                        etapa=etapa,
                                        ubicacion=ubicacion,
                                        adjudicacion=adjudicacion,
                                        financiamiento=financiamiento
                                        )

                                        print(f"Se ha creado una nueva instancia de Obra para el índice {index}.")

                        except Licitacion.DoesNotExist:
                                print(f"No se encontró la licitación con el año {licitacion_anio} y el número de contratación {nro_contratacion}.")

                except Exception as e:
                        print(f"Error al insertar un nuevo registro en la tabla Obra: {e}")

                print("Se han persistido los datos en la BD.")           
                        
                        
                        

                        #raise 'ERROR: cargar_datos no implementado'
                        #pass
                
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