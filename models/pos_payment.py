from odoo import fields, models

class PosPayment(models.Model):
    _inherit = 'pos.payment'

    pos_dual_currency_rate = fields.Float(
        string="Dual Currency Rate",
        digits=(12, 6),
        readonly=True,
    )
    amount_dual_currency = fields.Float(
        string="Amount in Dual Currency",
        digits='Account',
        readonly=True,
    )