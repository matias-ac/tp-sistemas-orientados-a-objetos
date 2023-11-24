from peewee import *
#from modelo_orm import *
from base_model import BaseModel
from tipo_de_obra import TipoDeObra
from entorno import Entorno
from area_responsable import AreaResponsable
from etapa import Etapa
from ubicacion import Ubicacion
from adjudicacion import Adjudicacion
from tipo_de_financiamiento import TipoDeFinanciamiento

class Obra(BaseModel):
    id = AutoField()
    nombre = CharField(max_length=300)
    descripcion = CharField(max_length=500)
    mano_obra = IntegerField(default=0)
    porcentaje_avance = FloatField(default=0)
    destacada = BooleanField(default=False)
    tipo_de_obra = ForeignKeyField(TipoDeObra,backref='obras')
    fecha_inicio = CharField(default='Sin definir') # Ver de usar tipo de dato Date
    fecha_fin_inicial = CharField(default='Sin definir') # Mismo caso fecha_inicio
    plazo_meses = IntegerField(4)
    entorno = ForeignKeyField(Entorno,backref='obras')
    area_responsable = ForeignKeyField(AreaResponsable,backref='obras')
    etapa = ForeignKeyField(Etapa,backref='obras')
    ubicacion = ForeignKeyField(Ubicacion,backref='obras')
    adjudicacion = ForeignKeyField(Adjudicacion,backref='obras', null=True)
    financiamiento = ForeignKeyField(TipoDeFinanciamiento, backref='obras', null=True)

    class Meta:
        db_table = 'obras'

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
            nuevo_proyecto = Obra(
                nombre = nombre, 
                descripcion = descripcion,
                tipo_de_obra = tipo_de_obra,
                entorno = entorno,
                area_responsable = area_responsable,
                ubicacion = ubicacion,
                etapa=etapa_inicial
                )
            return nuevo_proyecto

    def iniciar_contratacion(self):
        # debe asignar tipo_contratacion y nro_contratacion
        pass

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