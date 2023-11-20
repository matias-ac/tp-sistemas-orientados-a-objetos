from peewee import AutoField, CharField
from base_model import BaseModel

class AreaResponsable(BaseModel):
    id = AutoField() # primary_key=True está implícito
    nombre = CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'areas_responsables'

#bd_obras_urbanas.connect()
#bd_obras_urbanas.create_tables([AreaResponsable])