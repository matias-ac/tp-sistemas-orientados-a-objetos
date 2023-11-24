from obra import Obra
from peewee import *
from tipo_de_contratacion import TipoDeContratacion

if False:
    tipo_contratacion = TipoDeContratacion(nombre='Licitación Pública')
    tipo_contratacion.save()

# tipo_contratacion_elegida = TipoDeContratacion.select().where(TipoDeContratacion.id == 1).first()
# print(tipo_contratacion_elegida.nombre)

# Obra.iniciar_contratacion(1, tipo_contratacion_elegida, 'numero de contratacion de prueba', 2023)
# obra = Obra.select().where(Obra.id == 1).first()
# print(obra.nombre)

print('VER TODAS LA SOBRAS', Obra.ver_todas_las_obras())