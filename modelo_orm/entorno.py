from peewee import AutoField, CharField
from base_model import BaseModel

class Entorno(BaseModel):
    id = AutoField()
    nombre = CharField(max_length=100)

    class Meta: 
        db_table = 'entornos'