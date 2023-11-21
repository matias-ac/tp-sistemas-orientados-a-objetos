from bd import bd
from adjudicacion import Adjudicacion
from area_responsable import AreaResponsable
from barrio import Barrio
from comuna import Comuna
from empresa import Empresa
from entorno import Entorno
from etapa import Etapa
from licitacion import Licitacion
from obra import Obra
from tipo_de_contratacion import TipoDeContratacion
from tipo_de_financiamiento import TipoDeFinanciamiento
from tipo_de_obra import TipoDeObra
from ubicacion import Ubicacion
from gestionar_obras import GestionarObra

# from peewee import SqliteDatabase
# NOMBRE = 'obras_urbanas'
# RUTA = f'./database/{NOMBRE}.db'

# bd = SqliteDatabase(RUTA)

try:
    GestionarObra.conectar_db()
except:
    print('Se ha generado un error en la conexión a la BD.')

try:
    bd.create_tables([
        Adjudicacion, 
        AreaResponsable,
        Barrio,
        Comuna,
        Empresa,
        Entorno,
        Etapa,
        Licitacion,
        Obra,
        TipoDeContratacion,
        TipoDeFinanciamiento,
        TipoDeObra,
        Ubicacion])
except:
    print('Algo falló al crear las tablas.')