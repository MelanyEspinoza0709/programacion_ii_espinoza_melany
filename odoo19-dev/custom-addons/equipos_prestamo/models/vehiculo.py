from odoo import fields, models


class Vehiculo(models.Model):
    _name = 'estacionamiento.vehiculo'
    _description = 'Vehículo del estacionamiento'
    _rec_name = 'placa'
    _order = 'marca, modelo, placa'

    cliente_id = fields.Many2one(
        'estacionamiento.cliente',
        string='Cliente',
        required=True,
        ondelete='restrict',
    )
    marca = fields.Char(string='Marca', required=True)
    modelo = fields.Char(string='Modelo', required=True)
    anio = fields.Integer(string='Año', required=True)
    placa = fields.Char(string='Placa', required=True)
    color = fields.Char(string='Color', required=True)
    valor_vehiculo = fields.Float(string='Valor del vehículo (USD)', default=0.0)

    _placa_unique = models.Constraint(
        'UNIQUE(placa)',
        'Ya existe un vehículo registrado con esta placa.',
    )
