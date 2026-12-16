# OPERACIONES CRUD, CONSULTAS Y AGREGACIONES EN ODOO SHELL

Cliente = env['estacionamiento.cliente']
Vehiculo = env['estacionamiento.vehiculo']
CEDULAS_PRACTICA = ['1753646247',
    '1753646248','1753646249','1753646251','1753646252',
]
PLACAS_PRACTICA = [
    'PCE-4821','PCF-7195','PCG-6241',
    'PCH-8053','PCI-3972','PCJ-1528','PCK-6407',
    'PCL-9183',
]
DOMINIO_CLIENTES_PRACTICA = [('cedula', 'in', CEDULAS_PRACTICA)]
DOMINIO_VEHICULOS_PRACTICA = [('placa', 'in', PLACAS_PRACTICA)]

#Creación y administración de registros (CRUD)-----------------

# 1.Crear al menos cinco registros en el primer modelo utilizando create().

clientes_practica = Cliente.search(DOMINIO_CLIENTES_PRACTICA, order='cedula')
print('\nActividad 1 - Clientes creados con create() en el archivo de datos')
print([(cliente.id, cliente.name) for cliente in clientes_practica])

# 2. La creación de ocho vehículos y su Many2one se demuestra en 01_datos_demo.py.
vehiculos_practica = Vehiculo.search(DOMINIO_VEHICULOS_PRACTICA, order='placa')
print('\nActividad 2 - Vehículos creados y vinculados con cliente_id')
print([(vehiculo.placa, vehiculo.cliente_id.name) for vehiculo in vehiculos_practica])

# 3.Consultar todos los registros del primer modelo utilizando search().

clientes = Cliente.search([], order='apellido, nombre')
print('\nActividad 3 - search() de todos los clientes')
print('Registro(s):', clientes)
print('Total de clientes:', len(clientes))

# 4.Consultar un cliente específico con browse().
cliente_base = Cliente.search([('cedula', '=', '1753646247')], limit=1)
cliente_browse = Cliente.browse(cliente_base.id)
print('\nActividad 4 - browse() de un cliente')
print(cliente_browse.id, cliente_browse.name)

# 5.Aplicar varias condiciones en un dominio de search().

clientes_filtrados = Cliente.search([
    ('cedula', 'in', CEDULAS_PRACTICA),
    ('apellido', 'ilike', 'a'),
])
print('\nActividad 5 - Clientes filtrados por dominio')
print([(cliente.name, cliente.apellido) for cliente in clientes_filtrados])

# 6. Modificar dos campos de un vehículo con write().
vehiculo_editar = Vehiculo.search([('placa', '=', 'PCE-4821')], limit=1)
print('\nActividad 6 - write() de dos campos en un registro')
print('Antes:', vehiculo_editar.placa, vehiculo_editar.color, vehiculo_editar.valor_vehiculo)
vehiculo_editar.write({'color': 'Azul marino', 'valor_vehiculo': 147500.00})
print('Después:', vehiculo_editar.placa, vehiculo_editar.color, vehiculo_editar.valor_vehiculo)

# 7. Modificar varios registros encontrados con search() y write().

vehiculos_menores = Vehiculo.search([
    ('placa', 'in', PLACAS_PRACTICA),
    ('valor_vehiculo', '<=', 200000.00),
])
print('\nActividad 7 - write() de varios registros por condición')
print('Encontrados:', vehiculos_menores.mapped('placa'))
vehiculos_menores.write({'color': 'Gris grafito'})
print('Colores actualizados:', vehiculos_menores.mapped('color'))

# 8.Comprobar que existe y luego eliminar un registro con unlink().

vehiculo_eliminar = Vehiculo.search([('placa', '=', 'PCL-9183')], limit=1)
print('\nActividad 8 - Verificar existencia antes de unlink()')
print('Existe antes:', bool(vehiculo_eliminar), vehiculo_eliminar.placa)
vehiculo_eliminar.unlink()
print('Cantidad después de unlink():', Vehiculo.search_count([
    ('placa', '=', 'PCL-9183'),
]))
env.cr.commit()

#CONSULTAS Y RELACIONES----------------------

# 9. Consultar vehículos que pertenecen a un cliente específico.
cliente_relacion = Cliente.search([('cedula', '=', '1753646247')], limit=1)
vehiculos_cliente = Vehiculo.search([('cliente_id', '=', cliente_relacion.id)])
print('\nActividad 9 - Vehículos de un cliente específico')
print(cliente_relacion.name, vehiculos_cliente.mapped('placa'))

# 10. Navegar desde Cliente a los vehículos por el One2many.
print('\nActividad 10 - Relación cliente.vehiculo_ids')
print(cliente_relacion.name, cliente_relacion.vehiculo_ids.mapped('placa'))

# 11. Combinar AND, OR y NOT en un dominio.
vehiculos_logicos = Vehiculo.search([
    '&',
    ('placa', 'in', PLACAS_PRACTICA),
    '|',
    ('marca', 'ilike', 'porsche'),
    '!',
    ('anio', '<', 2023),
])
print('\nActividad 11 - Dominio con &, | y !')
print(vehiculos_logicos.mapped('placa'))

# 12. Ordenar y limitar los resultados.
vehiculos_ordenados = Vehiculo.search(
    DOMINIO_VEHICULOS_PRACTICA,
    order='anio desc, placa asc',
    limit=3,
)
print('\nActividad 12 - order y limit')
print([(vehiculo.placa, vehiculo.anio) for vehiculo in vehiculos_ordenados])

# 13. Paginar resultados usando limit y offset.
pagina_1 = Vehiculo.search(
    DOMINIO_VEHICULOS_PRACTICA,
    order='placa asc',
    limit=3,
    offset=0,
)
pagina_2 = Vehiculo.search(
    DOMINIO_VEHICULOS_PRACTICA,
    order='placa asc',
    limit=3,
    offset=3,
)
print('\nActividad 13 - Paginación con limit y offset')
print('Página 1:', pagina_1.mapped('placa'))
print('Página 2:', pagina_2.mapped('placa'))

# 14. Leer campos de la relación Many2one.
vehiculo_relacionado = Vehiculo.search(
    [('placa', '=', 'PCF-7195')],
    limit=1,
)
print('\nActividad 14 - Acceso a datos relacionados')
print(
    vehiculo_relacionado.placa,
    '->',
    vehiculo_relacionado.cliente_id.name,
    '- cédula:',
    vehiculo_relacionado.cliente_id.cedula,
)

# 15. Contar vehículos de práctica con search_count().
cantidad_vehiculos = Vehiculo.search_count(DOMINIO_VEHICULOS_PRACTICA)
print('\nActividad 15 - Vehículos de práctica:', cantidad_vehiculos)

# 16. Agrupar por marca y contar con id:count.
conteo_por_marca = Vehiculo._read_group(
    domain=DOMINIO_VEHICULOS_PRACTICA,
    groupby=['marca'],
    aggregates=['id:count'],
)
print('\nActividad 16 - Conteo de vehículos por marca:', conteo_por_marca)

# 17. Sumar el valor de los vehículos.
suma_valores = Vehiculo._read_group(
    domain=DOMINIO_VEHICULOS_PRACTICA,
    groupby=[],
    aggregates=['valor_vehiculo:sum'],
)
print(f'\nActividad 17 - Valor total: ${suma_valores[0][0]:,.2f}')

# 18. Calcular el promedio del valor de los vehículos.
promedio_valores = Vehiculo._read_group(
    domain=DOMINIO_VEHICULOS_PRACTICA,
    groupby=[],
    aggregates=['valor_vehiculo:avg'],
)
print(f'\nActividad 18 - Valor promedio: ${promedio_valores[0][0]:,.2f}')

# 19.Obtener el valor mínimo y máximo de los vehículos.
extremos_valor = Vehiculo._read_group(
    domain=DOMINIO_VEHICULOS_PRACTICA,
    groupby=[],
    aggregates=['valor_vehiculo:min', 'valor_vehiculo:max'],
)
print(
    f'\nActividad 19 - Mínimo: ${extremos_valor[0][0]:,.2f}; '
    f'máximo: ${extremos_valor[0][1]:,.2f}'
)

# 20.Agrupar por cliente, contar vehículos y calcular promedio y suma.
analisis = Vehiculo._read_group(
    domain=DOMINIO_VEHICULOS_PRACTICA,
    groupby=['cliente_id'],
    aggregates=['id:count', 'valor_vehiculo:avg', 'valor_vehiculo:sum'],
)
print('\nActividad 20 - Conteo, promedio y suma por cliente:')
print([
    (cliente.name, cantidad, f"${promedio:,.2f}", f"${total:,.2f}")
    for cliente, cantidad, promedio, total in analisis
])

mayor_promedio = max(analisis, key=lambda fila: fila[2])
print(
    'Interpretación: el mayor valor promedio corresponde a '
    f'{mayor_promedio[0].name} (${mayor_promedio[2]:,.2f}).'
)
env.cr.commit()
