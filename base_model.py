from peewee import Model
#from bd import bd
from peewee import SqliteDatabase
NOMBRE = 'obras_urbanas'
RUTA = f'./database/{NOMBRE}.db'

bd = SqliteDatabase(RUTA)

class BaseModel(Model):
    class Meta:
        database = bd