from peewee import *
from base_model import BaseModel

class Obra(BaseModel):
    id = AutoField()
    nombre = CharField(max_length=300)
    descripcion = CharField(max_length=500)
    mano_obra = IntegerField(4)
    porcentaje_avance = FloatField(5)
    destacada = BooleanField()

    class Meta:
        db_table = 'obras'

    def nuevo_proyecto(self):
        # se inicia en etapa 'proyecto' --> debe asignar un nuevo valor a tabla 'etapas'
        # seria una nueva licitacion
        pass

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