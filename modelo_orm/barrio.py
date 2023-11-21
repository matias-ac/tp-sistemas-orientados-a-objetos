from peewee import AutoField, CharField, ForeignKeyField
from base_model import BaseModel
from comuna import Comuna

class Barrios(BaseModel):
    id = AutoField()
    nombre = CharField(max_length=100, unique = True)
    comuna = ForeignKeyField(Comuna,backref='barrios')

    class Meta:
        db_table = 'barrios'