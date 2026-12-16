/** @odoo-module */

import { patch } from "@web/core/utils/patch";
import { ProductCard } from "@point_of_sale/app/components/product_card/product_card";
import { formatCurrency } from "@web/core/currency";

patch(ProductCard.prototype, {
    setup() {
        super.setup();
    },

    get list_price_dual_currency() {
        const price = this.props.product?.list_price || 0;
        const dual_currency_rate = localStorage.getItem("pos_dual_currency_rate");
        const company_currency_id = localStorage.getItem("pos_dual_currency_id");
        const converted = price * dual_currency_rate;
        
        return formatCurrency(converted, company_currency_id);
    }
});