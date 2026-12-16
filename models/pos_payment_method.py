from odoo import models

class PosPaymentMethod(models.Model):
    _inherit = 'pos.payment.method'

    def _load_pos_data_fields(self, config):
        fields = super()._load_pos_data_fields(config)
        fields.append('journal_id')
        return fields