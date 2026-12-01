# from odoo import models, fields, api


# class equipos_prestamo(models.Model):
#     _name = 'equipos_prestamo.equipos_prestamo'
#     _description = 'equipos_prestamo.equipos_prestamo'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

