from peewee import AutoField, CharField
from base_model import BaseModel

class AreaResponsable(BaseModel):
    id = AutoField()
    nombre = CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'areas_responsables'