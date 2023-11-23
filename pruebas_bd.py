from obra import Obra
from tipo_de_obra import TipoDeObra
from area_responsable import AreaResponsable
from etapa import Etapa
from barrio import Barrio
from comuna import Comuna
from ubicacion import Ubicacion

salud = TipoDeObra(nombre='Salud')
educacion = TipoDeObra(nombre='Educacion')
vivienda = TipoDeObra(nombre='Vivienda')

area_salud = AreaResponsable(nombre='Area Salud')
area_educacion = AreaResponsable(nombre='Area Educacion')
area_vivienda = AreaResponsable(nombre='Area Vivienda')

etapa_proyecto = Etapa(nombre='Proyecto')
comuna_12 = Comuna(numero=12)
barrio_villa_urquiza = Barrio(nombre='Villa Urquiza', comuna=comuna_12)

ubicacion1 = Ubicacion(direccion='mendoza 1000', barrio=barrio_villa_urquiza)

salud.save()
educacion.save()
vivienda.save()
area_salud.save()
area_educacion.save()
area_vivienda.save()
etapa_proyecto.save()
comuna_12.save()
barrio_villa_urquiza.save()
ubicacion1.save()

nueva_obra = Obra(
    nombre='hola obra', 
    descripcion='probando la descripcion',
    tipo_de_obra = educacion,
    entorno='Villa Urquiza',
    area_responsable=area_educacion,
    etapa=etapa_proyecto,
    ubicacion=ubicacion1
    )

# nueva_obra2 = Obra(
#     nombre='hola obra 2', 
#     descripcion='probando la descripcion 2',
#     tipo_de_obra = salud,
#     entorno='Villa Urquiza',
#     area_responsable='Python',
#     etapa='Proyecto',
#     ubicacion='nada',
#     adjudicacion='Sin definir',
#     financiamiento='Sin definir'
#     )

print('OBRA:', nueva_obra)
nueva_obra.save()
#nueva_obra2.save()

consulta = Obra.select().where(Obra.tipo_de_obra == 2).order_by(Obra.nombre)
#print('consulta:', consulta)