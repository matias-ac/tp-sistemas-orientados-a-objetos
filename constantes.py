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
]

VALORES_NULOS_A_REEMPLAZAR = {
    'destacada': 'NO',
    'mano_obra': 0,
    'financiamiento': 'Sin especificar',
    'expediente-numero': 'Sin especificar'
}