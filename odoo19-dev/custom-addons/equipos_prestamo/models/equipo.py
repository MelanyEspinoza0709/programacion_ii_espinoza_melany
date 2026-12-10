from odoo import fields, models


class EquipoPrestamo(models.Model):
    _name = 'equipo.prestamos.equipo'
    _description = 'Equipo para préstamos'

    name = fields.Char(string='Nombre del equipo', required=True)
    codigo = fields.Char(string='Código', required=True)
    categoria = fields.Char(string='Categoría', required=True)
    estado = fields.Selection(
        [
            ('disponible', 'Disponible'),
            ('prestado', 'Prestado'),
            ('mantenimiento', 'Mantenimiento'),
        ],
        string='Estado',
        default='disponible',
        required=True,
    )

    prestamo_ids = fields.One2many(
        comodel_name='equipo.prestamos.prestamo',
        inverse_name='equipo_id',
        string='Historial de préstamos',
    )
    
    Vehiculo = env['estacionamiento.vehiculo']

Vehiculo.create([{'cliente_id': cliente.id,'marca': 'Toyota','modelo': 'Corolla','anio': 2020,'placa': 'ABC123','color': 'Blanco',},{'cliente_id': cliente.id,'marca': 'Honda','modelo': 'Civic','anio': 2022,'placa': 'DEF456','color': 'Negro',},])