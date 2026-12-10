from odoo import fields, models

class Etiqueta(models.Model):
    _name = 'equipos_prestamo.etiqueta'
    _description = 'Etiqueta'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de etiqueta', required=True)
    description = fields.Text(string='Descripción')
  