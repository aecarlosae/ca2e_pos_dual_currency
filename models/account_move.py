from odoo import api, fields, models

class AccountMove(models.Model):
    _inherit = 'account.move'

    dual_currency_rate = fields.Float(
        string="Dual Currency Rate",
        compute="_compute_dual_currency_rate",
        digits=(12, 4),
        store=False,  # Keep store=False to avoid missing column DB errors
    )

    @api.depends('pos_order_ids', 'company_id')
    def _compute_dual_currency_rate(self):
        for move in self:
            rate = 0.0
            # Elevate privileges to read PoS config or company settings
            sudo_move = move.sudo()
            
            if sudo_move.pos_order_ids:
                pos_order = sudo_move.pos_order_ids[0]
                if hasattr(pos_order.config_id, 'pos_dual_currency_rate'):
                    rate = pos_order.config_id.pos_dual_currency_rate
            
            if not rate and sudo_move.company_id:
                if hasattr(sudo_move.company_id, 'pos_dual_currency_rate'):
                    rate = sudo_move.company_id.pos_dual_currency_rate or 0.0

            move.dual_currency_rate = rate