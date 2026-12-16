import { patch } from "@web/core/utils/patch";
import { OrderReceipt } from "@point_of_sale/app/screens/receipt_screen/receipt/order_receipt";
import { formatCurrency } from "@web/core/currency";

patch(OrderReceipt.prototype, {
    get todayBCVRate() {
        const dual_currency_rate = localStorage.getItem("pos_dual_currency_rate");
        const company_currency_id = localStorage.getItem("company_currency_id");
        return formatCurrency(1 / parseFloat(dual_currency_rate), company_currency_id);
    },
});