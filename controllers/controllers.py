# -*- coding: utf-8 -*-
# from odoo import http


# class CustomPosLogo(http.Controller):
#     @http.route('/custom_pos_logo/custom_pos_logo', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/custom_pos_logo/custom_pos_logo/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('custom_pos_logo.listing', {
#             'root': '/custom_pos_logo/custom_pos_logo',
#             'objects': http.request.env['custom_pos_logo.custom_pos_logo'].search([]),
#         })

#     @http.route('/custom_pos_logo/custom_pos_logo/objects/<model("custom_pos_logo.custom_pos_logo"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('custom_pos_logo.object', {
#             'object': obj
#         })

