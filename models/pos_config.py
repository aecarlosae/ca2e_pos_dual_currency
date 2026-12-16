from odoo import api, fields, models

class PosConfig(models.Model):
    _inherit = 'pos.config'

    activate_pos_dual_currency = fields.Boolean(
        string="Activate Dual Currency",
        default=False,
        help="Activate dual currency in POS",
    )

    pos_dual_currency_id = fields.Many2one(
        'res.currency',
        string="Secondary Currency",
        help="Select the secondary currency used in the Point of Sale.",
        domain=lambda self: self._exclude_company_currency(),
    )
    
    def _exclude_company_currency(self):
        return [('id', '!=', self.env.company.currency_id.id)]

    pos_dual_currency_rate = fields.Float(
        compute="_compute_pos_dual_currency_info",
    )

    dual_currency_id = fields.Integer(
        compute="_compute_pos_dual_currency_info",
    )

    # KEEP IN MIND THAT Secondary Currency must be properly set in POS Dual Currency -> Secondary Currency
    @api.depends("pos_dual_currency_id", "currency_id")
    def _compute_pos_dual_currency_info(self):
        for config in self:
            if config.pos_dual_currency_id and config.currency_id:
                config.pos_dual_currency_rate = config.currency_id._get_conversion_rate(
                    from_currency=config.currency_id,
                    to_currency=config.pos_dual_currency_id,
                    company=config.company_id,
                    date=None,
                )
                config.dual_currency_id = config.pos_dual_currency_id.id
            else:
                config.pos_dual_currency_rate = 0.0
                config.dual_currency_id = 0

    # This allows to use multi-currency in the pos and select product currency, this is not a validation, just a 
    # constraint to validate the data. We supress the constraint for now.
    @api.constrains('pricelist_id', 'use_pricelist', 'available_pricelist_ids', 'journal_id', 'invoice_journal_id', 'payment_method_ids')
    def _check_currencies(self):
        for config in self:
            if config.use_pricelist and config.pricelist_id and config.pricelist_id not in config.available_pricelist_ids:
                raise ValidationError(_("The default pricelist must be included in the available pricelists."))

            # Check if the config's payment methods are compatible with its currency
            # for pm in config.payment_method_ids:
            #     if pm.journal_id and pm.journal_id.currency_id and pm.journal_id.currency_id != config.currency_id:
            #         raise ValidationError(_("All payment methods must be in the same currency as the Sales Journal or the company currency if that is not set."))

            # if config.use_pricelist and any(config.available_pricelist_ids.mapped(lambda pricelist: pricelist.currency_id != config.currency_id)):
            #     raise ValidationError(_("All available pricelists must be in the same currency as the company or"
            #                             " as the Sales Journal set on this point of sale if you use"
            #                             " the Accounting application."))
            if config.invoice_journal_id.currency_id and config.invoice_journal_id.currency_id != config.currency_id:
                raise ValidationError(_("The invoice journal must be in the same currency as the Sales Journal or the company currency if that is not set."))

