import { OrderDisplay } from "@point_of_sale/app/components/order_display/order_display";
import { patch } from "@web/core/utils/patch";
import { usePos } from "@point_of_sale/app/hooks/pos_hook";
import { formatCurrency } from "@web/core/currency";

patch(OrderDisplay.prototype, {
    setup() {
        super.setup();
        this.pos = usePos();
    },

    get secondaryCurrency() {
        if (
            !this.pos?.config?.activate_pos_dual_currency ||
            !this.pos?.config?.dual_currency_id
        ) {
            return null;
        }

        return {rate: this.pos.config.pos_dual_currency_rate, id: this.pos.config.dual_currency_id};
    },

    get secondaryCurrencyPriceExcl() {
        const currency = this.secondaryCurrency;

        if (!currency) {
            return null;
        }

        return formatCurrency(
            this.order.priceExcl * currency.rate,
            currency.id
        );
    },

    get secondaryCurrencyTaxes() {
        const currency = this.secondaryCurrency;

        if (!currency) {
            return null;
        }

        return formatCurrency(
            this.order.amountTaxes * currency.rate,
            currency.id
        );
    },

    get secondaryCurrencyPriceIncl() {
        const currency = this.secondaryCurrency;

        if (!currency) {
            return null;
        }

        return formatCurrency(
            this.order.priceIncl * currency.rate,
            currency.id
        );
    },
});
