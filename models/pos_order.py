from odoo import fields, models

class PosOrder(models.Model):
    _inherit = 'pos.order'

    pos_dual_currency_rate = fields.Float(
        string="Dual Currency Rate",
        digits=(12, 6),
        readonly=True,
    )
    dual_currency_id = fields.Many2one(
        'res.currency',
        string="Dual Currency",
        readonly=True,
    )

    def _order_fields(self, ui_order):
        order_fields = super()._order_fields(ui_order)
        order_fields['pos_dual_currency_rate'] = ui_order.get('pos_dual_currency_rate', 0.0)
        order_fields['dual_currency_id'] = ui_order.get('dual_currency_id', False)
        return order_fields

    def _payment_fields(self, order, ui_payment):
        payment_fields = super()._payment_fields(order, ui_payment)
        payment_fields['pos_dual_currency_rate'] = ui_payment.get('pos_dual_currency_rate', 0.0)
        payment_fields['amount_dual_currency'] = ui_payment.get('amount_dual_currency', 0.0)
        return payment_fields