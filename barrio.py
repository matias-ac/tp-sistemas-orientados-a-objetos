from peewee import AutoField, CharField, ForeignKeyField
from base_model import BaseModel
from comuna import Comuna

class Barrio(BaseModel):
    id = AutoField()
    nombre = CharField(max_length=100)
    comuna = ForeignKeyField(Comuna,backref='barrios')

    class Meta:
        table_name = 'barrios'