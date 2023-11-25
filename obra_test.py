from obra import Obra
from peewee import *
from tipo_de_contratacion import TipoDeContratacion
from barrio import Barrio
from area_responsable import AreaResponsable

if False:
    tipo_contratacion = TipoDeContratacion(nombre='Licitación Pública')
    tipo_contratacion.save()

# tipo_contratacion_elegida = TipoDeContratacion.select().where(TipoDeContratacion.id == 1).first()
# print(tipo_contratacion_elegida.nombre)

# Obra.iniciar_contratacion(1, tipo_contratacion_elegida, 'numero de contratacion de prueba', 2023)
# obra = Obra.select().where(Obra.id == 1).first()
# print(obra.nombre)

# Obra.ver_obras()


# obras = Obra.obtener_obras()
# print(obras)

# for obra in obras:
#     print(obra['id'], obra['nombre'])




#Obra.obtener_obra_por_nombre('hola')
#print(obra.id)


#Obra.nuevo_proyecto()


# Barrio.obtener_barrio_por_nombre('Villa Lugano')

# barrios = Barrio.obtener_barrios()
# print(barrios)

# for barrio in barrios:
#     id = barrio['id']
#     nombre = barrio['nombre']
#     print(f'{id} {nombre}')



# barrio = Barrio.obtener_barrio_por_id(13)
# print(barrio.nombre)



# areas = AreaResponsable.obtener_areas_responsables()
# for area in areas:
#     id = area['id']
#     nombre = area['nombre']
#     print(f'{id} {nombre}')



#Obra.ver_obras_en_etapa_proyecto()

#Obra.iniciar_contratacion()

#print(Obra.adjudicar_obra())


#Obra.iniciar_obra()

#Obra.actualizar_porcentaje_avance()

#Obra.incrementar_plazo()

#Obra.incrementar_mano_obra()

#Obra.finalizar_obra()

#Obra.rescindir_obra()

Obra.adjudicar_obra()
