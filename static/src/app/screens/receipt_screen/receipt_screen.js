import { patch } from "@web/core/utils/patch";
import { ReceiptScreen } from "@point_of_sale/app/screens/receipt_screen/receipt_screen";
import { formatCurrency } from "@web/core/currency";

patch(ReceiptScreen.prototype, {
    get orderAmountPlusTip() {
        const order = this.currentOrder;
        if (!order) {
            return "";
        }

        const rate = this.pos.config?.pos_dual_currency_rate || 0;

        // Helper function to format single monetary value in dual currency
        const formatDual = (amount) => {
            const formattedAmount = this.env.utils.formatCurrency(amount);
            if (!rate) {
                return formattedAmount;
            }
            const dualAmount = amount * rate;
            const formattedDualAmount = formatCurrency(dualAmount, this.pos.config.pos_dual_currency_id.id);
            return `${formattedAmount} (${formattedDualAmount})`;
        };

        const orderTotalAmount = order.priceIncl;
        const tip_product_id = this.pos.config.tip_product_id?.id;
        const tipLine = order
            .getOrderlines()
            .find((line) => tip_product_id && line.product_id.id === tip_product_id);
        const tipAmount = tipLine ? tipLine.prices.total_included : 0;

        const baseAmount = orderTotalAmount - tipAmount;
        const orderAmountStr = formatDual(baseAmount);

        if (!tipAmount) {
            return orderAmountStr;
        }

        const tipAmountStr = formatDual(tipAmount);
        return `${orderAmountStr} + ${tipAmountStr} tip`;
    },
});