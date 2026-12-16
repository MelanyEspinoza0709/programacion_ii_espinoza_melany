# Actividades 1 y 2: crear clientes y vehículos de prueba relacionados.

Cliente = env['estacionamiento.cliente']
Vehiculo = env['estacionamiento.vehiculo']

clientes_practica = [
    {'nombre': 'Melany', 'apellido': 'Espinoza', 'cedula': '1753646247'},
    {'nombre': 'Sofia', 'apellido': 'Carson', 'cedula': '1753646248'},
    {'nombre': 'Elizabeth', 'apellido': 'Garcia', 'cedula': '1753646249'},
    {'nombre': 'Elena', 'apellido': 'Sol', 'cedula': '1753646251'},
    {'nombre': 'Fabio', 'apellido': 'Cruz', 'cedula': '1753646252'},
]

clientes_por_cedula = {}
for valores in clientes_practica:
    cliente = Cliente.search([('cedula', '=', valores['cedula'])], limit=1)
    if cliente:
        cliente.write(valores)
        accion = 'actualizado'
    else:
        cliente = Cliente.create(valores)
        accion = 'creado'
    clientes_por_cedula[valores['cedula']] = cliente
    print(f"Cliente {accion}: {cliente.id} - {cliente.name}")

vehiculos_practica = [
    {'cliente': '1753646247','marca': 'Porsche','modelo': '911 Carrera',
        'anio': 2023,'placa': 'PCE-4821','color': 'Negro','valor_vehiculo': 145000.00,
    },
    {
        'cliente': '1753646248','marca': 'Porsche','modelo': 'Panamera Turbo S',
        'anio': 2024,'placa': 'PCF-7195','color': 'Rojo','valor_vehiculo': 190000.00,
    },
    {
        'cliente': '1753646249','marca': 'Lamborghini','modelo': 'Huracan EVO',
        'anio': 2023,'placa': 'PCG-6241','color': 'Naranja',
        'valor_vehiculo': 310000.00,
    },
    {
        'cliente': '1753646248','marca': 'Mercedes-Benz','modelo': 'AMG GT',
        'anio': 2022,'placa': 'PCH-8053','color': 'Plata','valor_vehiculo': 180000.00,
    },
    {
        'cliente': '1753646251','marca': 'BMW','modelo': 'M8 Competition','anio': 2021,
        'placa': 'PCI-3972','color': 'Azul','valor_vehiculo': 150000.00,
    },
    {
        'cliente': '1753646252','marca': 'Audi','modelo': 'R8 V10',
        'anio': 2023,'placa': 'PCJ-1528','color': 'Gris','valor_vehiculo': 200000.00,
    },
    {
        'cliente': '1753646251','marca': 'Bentley','modelo': 'Continental GT','anio': 2024,'placa': 'PCK-6407',
        'color': 'Negro','valor_vehiculo': 280000.00,
    },
    {
        'cliente': '1753646252','marca': 'Rolls-Royce',
        'modelo': 'Cullinan','anio': 2024,'placa': 'PCL-9183','color': 'Blanco',
        'valor_vehiculo': 400000.00,
    },
]

#2 - Crear vehículos relacionados con sus clientes

for datos in vehiculos_practica:
    valores = {
        'cliente_id': clientes_por_cedula[datos['cliente']].id,
        'marca': datos['marca'],
        'modelo': datos['modelo'],
        'anio': datos['anio'],
        'placa': datos['placa'],
        'color': datos['color'],
        'valor_vehiculo': datos['valor_vehiculo'],
    }
    vehiculo = Vehiculo.search([('placa', '=', datos['placa'])], limit=1)
    if vehiculo:
        vehiculo.write(valores)
        accion = 'actualizado'
    else:
        vehiculo = Vehiculo.create(valores)
        accion = 'creado'
    print(
        f"Vehículo {accion}: {vehiculo.placa} - "
        f"Cliente: {vehiculo.cliente_id.name} - "
        f"Valor aprox.: ${vehiculo.valor_vehiculo:,.2f}"
    )

env.cr.commit()
print('Datos de práctica guardados correctamente.')
