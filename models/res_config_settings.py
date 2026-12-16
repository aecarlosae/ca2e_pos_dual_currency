# -*- coding: utf-8 -*-
# Part of ca2e_pos_dual_currency. See LICENSE file for full copyright and licensing details.
from odoo import api, fields, models

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'
    
    activate_pos_dual_currency = fields.Boolean(
        related='pos_config_id.activate_pos_dual_currency',
        readonly=False,
    )

    pos_dual_currency_id = fields.Many2one(
        'res.currency',
        related='pos_config_id.pos_dual_currency_id',
        readonly=False,
    )

    """
    Extracts 'pos_dual_currency_id' and 'activate_pos_dual_currency' from vals_list 
    BEFORE calling super().create(), as the res.config.settings (TransientModel) ORM 
    clears/discards non-native relational values during the super() process.
    Subsequently, explicitly writes the captured values to the active pos.config.
    """
    @api.model_create_multi
    def create(self, vals_list):
        # 1. CAPTURE RAW RPC VALUES BEFORE ANY SUPER() ALTERATION
        extracted_data = []
        for vals in vals_list:
            extracted_data.append({
                'pos_config_id': vals.get('pos_config_id'),
                'activate_pos_dual_currency': vals.get('activate_pos_dual_currency'),
                'pos_dual_currency_id': vals.get('pos_dual_currency_id'),
            })

        # 2. Execute TransientModel creation
        records = super().create(vals_list)

        # 3. SAVE TO POS.CONFIG USING PREVIOUSLY CAPTURED DATA
        for record, data in zip(records, extracted_data):
            # Use pos_config_id from created record, or from raw payload if not yet linked
            target_pos = record.pos_config_id or (
                self.env['pos.config'].browse(data['pos_config_id']) if data['pos_config_id'] else False
            )
            
            if target_pos:
                write_vals = {}
                if data['activate_pos_dual_currency'] is not None:
                    write_vals['activate_pos_dual_currency'] = data['activate_pos_dual_currency']
                if data['pos_dual_currency_id'] is not None:
                    write_vals['pos_dual_currency_id'] = data['pos_dual_currency_id']

                if write_vals:
                    target_pos.sudo().write(write_vals)

        return records