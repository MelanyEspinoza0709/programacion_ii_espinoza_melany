# from odoo import http


# class EquiPosPrestamos(http.Controller):
#     @http.route('/equipos_prestamo/equipos_prestamo', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/equipos_prestamo/equipos_prestamo/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('equipos_prestamo.listing', {
#             'root': '/equipos_prestamo/equipos_prestamo',
#             'objects': http.request.env['equipos_prestamo.equipos_prestamo'].search([]),
#         })

#     @http.route('/equipos_prestamo/equipos_prestamo/objects/<model("equipos_prestamo.equipos_prestamo"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('equipos_prestamo.object', {
#             'object': obj
#         })

