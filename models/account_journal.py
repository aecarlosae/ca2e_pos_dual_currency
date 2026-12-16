from odoo import models

class AccountJournal(models.Model):
    _inherit = 'account.journal'

    def _load_pos_data_fields(self, config):
        fields = super()._load_pos_data_fields(config)
        fields.extend(['name', 'code', 'type', 'currency_id'])
        return fields

    def _load_pos_data_domain(self, data):
        # Fetch journals linked to all payment methods configured for this POS session
        config = self.env['pos.config'].browse(data['pos.config']['data'][0]['id'])
        journal_ids = config.payment_method_ids.mapped('journal_id').ids
        return [('id', 'in', journal_ids)]