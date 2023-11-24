from obra import *
import pandas as pd
from constantes import *
from gestionar_obra_publica import GestionarObraPublica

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

# funcion importar datos para mostrar las opciones al usuario como estan en la tabla 
def importar_dato(cvs: str, columna:list):
    try: 
        df = pd.read_csv(cvs, usecols=columna)
        return df
    except FileNotFoundError as e:
        print('error')

buscar_barrios = importar_dato(DATASET, ['barrio'])
uniques_barrios = buscar_barrios['barrio'].str.lower().drop_duplicates().to_list()
#print(uniques_barrios)

buscar_areas = importar_dato(DATASET, ['area_responsable'])
unique_areas = buscar_areas['area_responsable'].str.lower().drop_duplicates().to_list()
#print(unique_areas)

###############################################################

# para los valores correspondientes a registros de tablas relacionadas (foreign key)
# (tipo_de_obra, entorno, area_responsable, etapa, ubicacion, adjudicacion, financiamiento), 
# el valor ingresado debe buscarse en la tabla correspondiente mediante sentencia 
# de búsqueda ORM, para obtener la instancia relacionada, si el valor ingresado no 
# existe en la tabla, se le debe informar al usuario y solicitarle un nuevo ingreso por teclado.    

def mostrar_barrios():
    print('# Elegir numero correspondiente al barrio: ')
    for barrio in BARRIOS:
        opcion = barrio['opcion']
        nombre = barrio['nombre']
        print(f'{opcion}: {nombre}')


def ejecutar_opcion_ingresada(opcion:int):
    match opcion:
        case 1: 
            print('\n|=========| Iniciar nuevo proyecto |==========|')
            nombre = str(input('# Ingrese el nombre del proyecto: '))
            descripcion = str(input('# Ingrese la descripcion: '))
            # barrio = mostrar_barrios() 
            
            # GestionarObraPublica.nuevo_proyecto()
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
            # GestionarObraPublica.iniciar_contratacion()
            #       ---
            # asigna
            # tipoContratacion (valor existente en la bd)
            # nro_contratacion

        case 3: 
            print('\n|=========| Adjudicar obra |==========|')
            # empresa =
            nro_expediente = str(input('# Ingrese el numero de expediente: '))
            # GestionarObraPublica.adjudicar_obra()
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
            # GestionarObraPublica.iniciar_obra()
            #       -------
            # asigna:
            # destacada
            # fecha_inicio
            # fecha_fin_inicio
            # fuente_financiamiento (existente en la bd)
            # mano_obra

        case 5:
            print('\n|=========| Actualizar porcentaje de avance |==========|')
            # GestionarObraPublica.actualizar_porcentaje_obra()
            # actualiza atributo:
            # porcentaje_avance

        case 6:
            print('\n|=========| Incrementar plazo |==========|')
            # GestionarObraPublica.incrementar_plazo()
            # actualiza atributo:
            # plazo_meses

        case 7: 
            print('\n|=========| Incrementar mano de obra |==========|')
            # GestionarObraPublica.incrementar_mano_obra()
            # actualiza atributo:
            # mano_obra

        case 8:
            print('\n|=========| Finalizar una obra |==========|')
            # GestionarObraaPublica.finalizar_obra()
            # actualiza:
            # etapa => FINALIZADA
            # porcentaje_avanza => 100

        case 9:
            print('\n|=========| Rescindir una obra |==========|')
            # GestionarObraPublica.rescindir_obra()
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