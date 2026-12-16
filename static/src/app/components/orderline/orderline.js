import { Orderline } from "@point_of_sale/app/components/orderline/orderline";
import { patch } from "@web/core/utils/patch";
import { usePos } from "@point_of_sale/app/hooks/pos_hook";
import { formatCurrency } from "@web/core/currency";

patch(Orderline.prototype, {
    setup() {
        super.setup();
        this.pos = usePos();
    },

    get secondaryCurrencyPrice() {
        if (!this.pos.config.activate_pos_dual_currency || !this.pos.config.dual_currency_id) {
            return null;
        }

        const lineTotal = this.line.price_unit * this.line.qty;

        return formatCurrency(
            lineTotal * this.pos.config.pos_dual_currency_rate,
            this.pos.config.dual_currency_id
        );
    },

    get lineScreenValues() {
        return {
            ...super.lineScreenValues,
            secondaryCurrencyPrice: this.secondaryCurrencyPrice,
        };
    },
});
