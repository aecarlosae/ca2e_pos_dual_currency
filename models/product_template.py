from odoo import fields, models

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    # TODO: exclude company currency from this list
    # breaking herence with the company and fixing USD by default
    currency_id = fields.Many2one(
        'res.currency', 
        string='Product Currency', 
        related=False, 
        default=lambda self: self.env.ref('base.USD'),
        store=True,
        readonly=False
    )

    # redirecting cost currency to product currency
    cost_currency_id = fields.Many2one(
        'res.currency',
        string='Cost Currency',
        related='currency_id',
        depends=['currency_id'],
        readonly=True
    )