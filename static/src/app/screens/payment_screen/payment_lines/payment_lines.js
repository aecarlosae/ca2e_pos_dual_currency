import { patch } from "@web/core/utils/patch";
import { PaymentScreenPaymentLines } from "@point_of_sale/app/screens/payment_screen/payment_lines/payment_lines";
import { formatCurrency } from "@web/core/currency";

patch(PaymentScreenPaymentLines.prototype, {
    setup() {
        super.setup(...arguments);
    },

    getSecondaryAmount(line) {
        const rate = this.pos.config.pos_dual_currency_rate;
        
        if (!rate || !line) return;
        
        return formatCurrency(line.getAmount() * rate, this.pos.config.dual_currency_id);
    },
});