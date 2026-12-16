import { patch } from "@web/core/utils/patch";
import { PaymentScreenStatus } from "@point_of_sale/app/screens/payment_screen/payment_status/payment_status";
import { formatCurrency } from "@web/core/currency";
import { usePos } from "@point_of_sale/app/hooks/pos_hook";

patch(PaymentScreenStatus.prototype, {
    setup() {
        super.setup(...arguments);
        this.pos = usePos();
    },

    getSecondaryStatusAmount() {
        if (!this.pos.config.pos_dual_currency_rate) {
            return "";
        }

        const rawAmount = !this.isRemaining ? this.order.change : this.order.remainingDue;
        const secondaryAmount = rawAmount * this.pos.config.pos_dual_currency_rate;

        return formatCurrency(secondaryAmount, this.pos.config.dual_currency_id);
    },
});