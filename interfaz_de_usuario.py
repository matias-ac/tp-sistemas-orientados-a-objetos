from obra import *
import pandas as pd
from constantes import DATASET

TEXTO_ENCABEZADO = '''
|==========================================================|
|---------------| BASE DE DATOS: OBRAS     |---------------|
|==========================================================|
'''

TEXTO_OPCIONES = '''
|==========================================================|
|-----------------| Opciones disponibles |-----------------|
|----------------------------------------------------------|
| - Opción 1: Nuevo proyecto                               |
| - Opción 2: Iniciar contratación                         |
| - Opción 3: Adjudicar obra                               |
| - Opción 4: Iniciar obra                                 |
| - Opción 5: Actualizar porcentaje avance                 |
| - Opción 6: Incrementar plazo                            |
| - Opción 7: Incrementar mano obra                        |
| - Opción 8: Finalizar obra                               |
| - Opción 9: Rescindir obra                               |
|----------------------------------------------------------|
'''

ERROR_GENERICO = '# Operación fallida, intente nuevamente'

# funciones para buscar las opciones que puede ingresar el usuario
def importar_barrios(csv: str):
    try:
        df = pd.read_csv(csv, usecols=['barrio'])
        return df
    except FileNotFoundError as e:
        print('error')

barrios = importar_barrios(DATASET)
unique_barrios = barrios['barrio'].str.lower().drop_duplicates().tolist()
#print(unique_barrios)

def importar_areas_responsables(cvs: str):
    try: 
        df = pd.read_csv(cvs, usecols=['area_responsable'])
        return df
    except FileNotFoundError as e:
        print('error')

areas = importar_areas_responsables(DATASET)
unique_areas = areas['area_responsable'].str.lower().drop_duplicates().to_list()
#print(unique_areas)

def importar_tipos_obras(cvs: str):
    try:
        df = pd.read_csv(cvs, usecols=['tipo'])
        return df
    except FileNotFoundError as e:
        print('error')

tipos = importar_tipos_obras(DATASET)
unique_tipos = tipos['tipo'].str.lower().drop_duplicates().to_list()
#print(unique_tipos)


###############################################################

# para los valores correspondientes a registros de tablas relacionadas (foreign key)
# (tipo_de_obra, entorno, area_responsable, etapa, ubicacion, adjudicacion, financiamiento), 
# el valor ingresado debe buscarse en la tabla correspondiente mediante sentencia 
# de búsqueda ORM, para obtener la instancia relacionada, si el valor ingresado no 
# existe en la tabla, se le debe informar al usuario y solicitarle un nuevo ingreso por teclado.    
    

def ejecutar_opcion_ingresada(opcion:int):
    match opcion:
        case 1: 
            print('\n|=========| Iniciar nuevo proyecto |==========|')
            nombre = str(input('# Ingrese el nombre del proyecto: '))
            descripcion = str(input('# Ingrese la descripcion: '))
            # tipo_obra = 
            # area_responsable =
            # barrio = 
            # nuevo_proyecto()
            #       ---
            # define:
            # etapa => PROYECTO
            # los valores de 
            #       tipo_de_obra, area_responsable y barrio 
            # deben ser alguno de los existentes en la db
                  
        case 2:
            print('\n|=========| Insertar nueva contratacion |==========|')
            # tipo_contratacion = 
            nro_contratacion = str(input('# Ingrese el numero de contratacion: '))
            # iniciar_contratacion()
            #       ---
            # asigna
            # tipoContratacion (valor existente en la bd)
            # nro_contratacion

        case 3: 
            print('\n|=========| Adjudicar obra |==========|')
            # empresa =
            nro_expediente = str(input('# Ingrese el numero de expediente: '))
            # adjudicar_obra()
            #       ----
            # asigna
            # empresa (existente en la bd)
            # nro_expediente

        case 4: 
            print('\n|=========| Iniciar obra |==========|')
            destacada = str(input('# Es destacada? *Ingrese SI o NO* '))
            fecha_inicio = str(input('# Ingrese la fecha de inicio: '))
            fecha_fin_inicio = str(input('# Ingrese la fecha final: '))
            # fuente_financiamiento =
            mano_obra = int(input('# Ingrese la cantidad de trabajadores: ')) 
            # iniciar_obra()
            #       -------
            # asigna:
            # destacada
            # fecha_inicio
            # fecha_fin_inicio
            # fuente_financiamiento (existente en la bd)
            # mano_obra

        case 5:
            print('\n|=========| Actualizar porcentaje de avance |==========|')
            # actualizar_porcentaje_obra()
            # actualiza atributo:
            # porcentaje_avance

        case 6:
            print('\n|=========| Incrementar plazo |==========|')
            # incrementar_plazo()
            # actualiza atributo:
            # plazo_meses

        case 7: 
            print('\n|=========| Incrementar mano de obra |==========|')
            # incrementar_mano_obra()
            # actualiza atributo:
            # mano_obra

        case 8:
            print('\n|=========| Finalizar una obra |==========|')
            # finalizar_obra()
            # actualiza:
            # etapa => FINALIZADA
            # porcentaje_avanza => 100

        case 9:
            print('\n|=========| Rescindir una obra |==========|')
            # rescindir_obra()
            # actualiza:
            # etapa => RESCINDIDA

def ejecutar_programa():
    # print(TEXTO_ENCABEZADO)
    # print(TEXTO_OPCIONES)

    try:
        print('\n|============| Ingresar una opción del 1 al 9 |============|')
        opcion_ingresada = int(input('# Opcion a ingresar: '))
        ejecutar_opcion_ingresada(opcion_ingresada)
    except ValueError:
        print('# Opción invalida')

ejecutar_programa()