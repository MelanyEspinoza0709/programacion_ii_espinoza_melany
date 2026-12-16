from odoo import api, fields, models

class Cliente(models.Model):
    _name = 'estacionamiento.cliente'
    _description = 'Cliente del estacionamiento'
    _order = 'apellido, nombre, id'

    nombre = fields.Char(string='Nombre', required=True)
    apellido = fields.Char(string='Apellido', required=True)
    cedula = fields.Char(string='Cédula', required=True)
    telefono = fields.Char(string='Teléfono')
    correo = fields.Char(string='Correo electrónico')
    vehiculo_ids = fields.One2many(
        'estacionamiento.vehiculo',
        'cliente_id',
        string='Vehículos',
    )
    name = fields.Char(
        string='Nombre completo',
        compute='_compute_name',
        store=True,
    )

    _cedula_unique = models.Constraint(
        'UNIQUE(cedula)',
        'Ya existe un cliente registrado con esta cédula.',
    )

    @api.depends('nombre', 'apellido')
    def _compute_name(self):
        for cliente in self:
            cliente.name = ' '.join(
                filter(None, [cliente.nombre, cliente.apellido])
            )
