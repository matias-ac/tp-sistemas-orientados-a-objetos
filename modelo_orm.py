from bd import bd
from modelo_orm import Empresa
from modelo_orm import AreaResponsable
from gestionar_obras import GestionarObra

try:
    GestionarObra.conectar_db()
except:
    print('Se ha generado un error en la conexión a la BD.')

try:
    bd.create_tables([Empresa, AreaResponsable])
except:
    print('Algo falló al crear las tablas.')