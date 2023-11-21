from peewee import AutoField, CharField
from base_model import BaseModel

class Empresa(BaseModel):
    id = AutoField()
    cuit = CharField(max_length=11, unique=True)
    razon_social = CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'empresas'

#empresa = Empresa('30548939689', 'Hola Mundo SA')
#print(empresa)
#print('hola mundo')