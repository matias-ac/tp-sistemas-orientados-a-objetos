from peewee import AutoField, CharField
from base_model import BaseModel

class Empresa(BaseModel):
    id = AutoField()
    cuit = CharField(max_length=11)
    razon_social = CharField(max_length=100)

    class Meta:
        table_name = 'empresas'