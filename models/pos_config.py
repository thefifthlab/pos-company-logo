from odoo import fields, models

class PosConfig(models.Model):
    _inherit = 'pos.config'

    custom_logo = fields.Binary(string="Custom POS Logo")