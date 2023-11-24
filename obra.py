from adjudicacion import Adjudicacion
from area_responsable import AreaResponsable
from base_model import BaseModel
from entorno import Entorno
from etapa import Etapa
from licitacion import Licitacion
from peewee import *
from tipo_de_contratacion import TipoDeContratacion
from tipo_de_financiamiento import TipoDeFinanciamiento
from tipo_de_obra import TipoDeObra
from ubicacion import Ubicacion


class Obra(BaseModel):
    id = AutoField()
    nombre = CharField(max_length=300)
    descripcion = CharField(max_length=500)
    mano_obra = IntegerField(default=0)
    porcentaje_avance = FloatField(default=0)
    destacada = BooleanField(default=False)
    tipo_de_obra = ForeignKeyField(TipoDeObra, backref='obras')
    fecha_inicio = CharField(default='Sin definir') # Ver de usar tipo de dato Date
    fecha_fin_inicial = CharField(default='Sin definir') # Mismo caso fecha_inicio
    plazo_meses = IntegerField(4)
    entorno = ForeignKeyField(Entorno, backref='obras')
    area_responsable = ForeignKeyField(AreaResponsable, backref='obras')
    etapa = ForeignKeyField(Etapa, backref='obras')
    ubicacion = ForeignKeyField(Ubicacion, backref='obras')
    licitacion = ForeignKeyField(Licitacion, backref='obras', null=True)
    adjudicacion = ForeignKeyField(Adjudicacion, backref='obras', null=True)
    financiamiento = ForeignKeyField(TipoDeFinanciamiento, backref='obras', null=True)

    class Meta:
        table_name = 'obras'

    def ver_todas_las_obras():
        obras = Obra.select(Obra.nombre)
        for obra in obras:
            print(obra.nombre)

    def nuevo_proyecto(
        nombre: str, 
        descripcion: str, 
        tipo_de_obra: TipoDeObra,
        entorno: Entorno,
        area_responsable: AreaResponsable,
        ubicacion: Ubicacion
        ):
            print('ADENTRO DEL METODO')
            etapa_inicial = Etapa.select().where(Etapa.id == 1).first()        
            return Obra(
                nombre = nombre, 
                descripcion = descripcion,
                tipo_de_obra=tipo_de_obra,
                entorno=entorno,
                area_responsable=area_responsable,
                ubicacion = ubicacion,
                etapa = etapa_inicial
                )

    def iniciar_contratacion(id_obra: int, tipo_contratacion: TipoDeContratacion, nro_contratacion: str, anio: int):
        nueva_licitacion = Licitacion(tipo_contratacion=tipo_contratacion, nro_contratacion=nro_contratacion, anio=anio)
        nueva_licitacion.save()
        obra_a_licitar = Obra.select().where(Obra.id == id_obra).first()
        print('OBRA SELECCIONADA:', obra_a_licitar.nombre)
        obra_a_licitar.licitacion = nueva_licitacion
        obra_a_licitar.save()
        print('ID LICITACION SELECCIONADA:', obra_a_licitar.licitacion)
        
        # debe asignar tipo_contratacion y nro_contratacion
        #pass

    def adjudicar_obra(self):
        # debe asignar la empresa y el nro_expediente
        pass

    def iniciar_obra(self):
        # debe asignar valores a:
        # destacada, fecha_inicio, fecha_fin_inicial, fuente_financiamiento, mano_obra
        pass

    def actualizar_porcentaje_avance(self):
        pass

    def incrementar_plazo(self):
        pass

    def incrementar_mano_obra(self):
        pass

    def finalizar_obra(self):
        pass

    def rescindir_obra(self):
        pass