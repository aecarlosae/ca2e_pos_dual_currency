from odoo import api, fields, models

class SaleOrder(models.Model):
    _inherit = "sale.order"

    # Ensure currency_id is editable on quotes
    currency_id = fields.Many2one(
        "res.currency",
        string="Moneda",
        required=True,
        default=lambda self: self.env.company.currency_id,
        readonly=False,
    )
    
    @api.onchange('currency_id')
    def _onchange_currency_id(self):
        if self.currency_id:
            # Search for a pricelist that uses this currency
            pricelist = self.env['product.pricelist'].search(
                [('currency_id', '=', self.currency_id.id)], limit=1
            )
            if pricelist:
                self.pricelist_id = pricelist.id
                # Trigger recomputation of order lines if any exist
                for line in self.order_line:
                    line._compute_price_unit()