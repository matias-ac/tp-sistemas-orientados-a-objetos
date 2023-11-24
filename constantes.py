DATASET = './dataset/observatorio-de-obras-urbanas.csv'

COLUMNAS_ELEGIDAS = [ 
    'entorno', 
    'nombre', 
    'etapa', 
    'tipo', 
    'area_responsable', 
    'descripcion', 
    'monto_contrato', 
    'comuna', 
    'barrio', 
    'direccion', 
    'fecha_inicio', 
    'fecha_fin_inicial', 
    'plazo_meses',
    'porcentaje_avance',
    'licitacion_oferta_empresa',
    'licitacion_anio',
    'contratacion_tipo',
    'nro_contratacion',
    'cuit_contratista',
    'mano_obra',
    'destacada',
    'expediente-numero',
    'financiamiento'
]

COLUMNAS_CON_REGISTROS_NULOS_A_ELIMINAR = [
    'entorno', #0
    'nombre', #1
    'etapa', #2
    'tipo', #3
    'area_responsable',#4
    'descripcion',#5
    'monto_contrato',#6
    'comuna', #7
    'barrio', #8
    'direccion', #9
    'fecha_inicio', #10
    'fecha_fin_inicial',#11
    'plazo_meses',#12
    'porcentaje_avance',#13
    'licitacion_oferta_empresa',#14
    'licitacion_anio',#15
    'contratacion_tipo',#16
    'nro_contratacion',#17
    'cuit_contratista',#18
    'mano_obra',#19
    'destacada'#20
]

VALORES_NULOS_A_REEMPLAZAR = {
    'destacada': 'NO',
    'mano_obra': 0,
    'financiamiento': 'Sin especificar',
    'expediente-numero': 'Sin especificar'
}