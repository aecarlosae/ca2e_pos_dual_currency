from odoo import models

class PosSession(models.Model):
    _inherit = 'pos.session'

    # This method is used to add the currency_id to the payment methods data
    # to display the correct currency symbol and rate in the closing popup.
    # By default, the currency_id is not added to the payment methods data
    # so the closing popup displays the wrong currency symbol
    def get_closing_control_data(self):
        data = super().get_closing_control_data()

        def _enrich_pm_currency(pm_list):
            if not pm_list:
                return
            
            # Extract IDs and batch search payment methods for performance
            pm_ids = [item['id'] for item in pm_list if 'id' in item]
            payment_methods = {pm.id: pm for pm in self.env['pos.payment.method'].browse(pm_ids)}

            for pm_data in pm_list:
                pm_obj = payment_methods.get(pm_data.get('id'))
                if pm_obj:
                    # Priority: Journal Currency -> Company Currency
                    currency = pm_obj.journal_id.currency_id or pm_obj.company_id.currency_id or self.currency_id
                    pm_data['currency_id'] = currency.id

        # 1. Enrich non-cash payment methods
        if 'non_cash_payment_methods' in data:
            _enrich_pm_currency(data['non_cash_payment_methods'])

        # 2. Enrich default cash details
        default_cash = data.get('default_cash_details')
        if default_cash:
            if isinstance(default_cash, list):
                _enrich_pm_currency(default_cash)
            elif isinstance(default_cash, dict) and 'id' in default_cash:
                _enrich_pm_currency([default_cash])

        # 3. Enrich additional cash payment methods list if present
        if 'cash_payment_methods' in data:
            _enrich_pm_currency(data['cash_payment_methods'])

        return data
    
    def _pos_data_process(self, loaded_data):
        super()._pos_data_process(loaded_data)
        # Pass the dual currency rate to the session params
        loaded_data['pos_dual_currency_rate'] = self.config_id.pos_dual_currency_rate
        loaded_data['pos_dual_currency_id'] = self.config_id.pos_dual_currency_id.id