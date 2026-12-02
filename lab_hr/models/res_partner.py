from odoo import fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    x_employee_code = fields.Char('Employee code')
import does_not_exist
