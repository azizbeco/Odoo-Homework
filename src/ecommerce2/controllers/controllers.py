# -*- coding: utf-8 -*-
# from odoo import http


# class Ecommerce(http.Controller):
#     @http.route('/ecommerce2/ecommerce2', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/ecommerce2/ecommerce2/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('ecommerce2.listing', {
#             'root': '/ecommerce2/ecommerce2',
#             'objects': http.request.env['ecommerce2.ecommerce2'].search([]),
#         })

#     @http.route('/ecommerce2/ecommerce2/objects/<model("ecommerce2.ecommerce2"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('ecommerce2.object', {
#             'object': obj
#         })

