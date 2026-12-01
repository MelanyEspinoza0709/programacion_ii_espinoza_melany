from odoo import fields, models

class Marca(models.Model):
    _name = 'equipos_prestamo.marca'
    _description = 'Marca'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de marca', required=True)
    description = fields.Text(string='Descripción')