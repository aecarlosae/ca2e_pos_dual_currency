import json
import logging
import os
from odoo import models, fields, api

_logger = logging.getLogger(__name__)

class ResCurrency(models.Model):
    _inherit = "res.currency"

    @api.model
    def cron_update_bcv_rates(self):
        """Sync BCV exchange rates from the shared docker volume JSON file."""
        file_path = "/etc/bcv-data/bcv_rates.json" # docker volume mount point

        if not os.path.exists(file_path):
            _logger.warning(f"BCV rate file not found at: {file_path}")
            return

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            # Schema: {"rates": {"dolar": 857.0058, "euro": ...}, "updated_at": "..."}
            rates = data.get("rates", {})
            dolar_rate = rates.get("dolar")

            if not dolar_rate or dolar_rate <= 0:
                _logger.warning("Invalid or missing 'dolar' rate in BCV JSON file.")
                return

            company = self.env.company
            ves_currency = self.env.ref("base.VEF", raise_if_not_found=False) or self.search([("name", "=", "VES")], limit=1)
            usd_currency = self.env.ref("base.USD")

            if not ves_currency or not usd_currency:
                _logger.error("USD or VES currency record missing in tenant database.")
                return

            today = fields.Date.today()

            # Target currency & rate calculation based on Company Base Currency:
            # - Base USD -> Target VES, rate = dolar_rate
            # - Base VES -> Target USD, rate = 1 / dolar_rate
            target_currency = ves_currency if company.currency_id == usd_currency else usd_currency
            calculated_rate = dolar_rate if company.currency_id == usd_currency else (1.0 / dolar_rate)

            existing_rate = self.env["res.currency.rate"].search([
                ("currency_id", "=", target_currency.id),
                ("name", "=", today),
                ("company_id", "=", company.id),
            ], limit=1)

            if existing_rate:
                existing_rate.write({"rate": calculated_rate})
            else:
                self.env["res.currency.rate"].create({
                    "currency_id": target_currency.id,
                    "name": today,
                    "rate": calculated_rate,
                    "company_id": company.id,
                })

            _logger.info(
                f"Successfully updated BCV USD rate ({dolar_rate} VES/USD) for company '{company.name}'"
            )

        except Exception as e:
            _logger.error(f"Error processing local BCV rates file: {str(e)}")