from peewee import AutoField, CharField
from base_model import BaseModel

class TipoDeContratacion(BaseModel):
    id = AutoField()
    nombre = CharField()

    class Meta:
        db_table = 'tipos_de_contratacion'