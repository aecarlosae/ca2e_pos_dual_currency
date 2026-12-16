import { Navbar } from "@point_of_sale/app/components/navbar/navbar";
import { patch } from "@web/core/utils/patch";
import { formatCurrency } from "@web/core/currency";

patch(Navbar.prototype, {
    get dualCurrencyRateText() {
        if (this.pos.config.pos_dual_currency_rate > 0) {
            // if the currency is Bs (937), return false
            if (this.pos.config.currency_id.iso_numeric == 937) {
                return formatCurrency(1 / this.pos.config.pos_dual_currency_rate, this.pos.config.currency_id.id);
            }

            return formatCurrency(this.pos.config.pos_dual_currency_rate, this.pos.config.dual_currency_id);
        }
        return false;
    }
});