import { patch } from "@web/core/utils/patch";
import { PosOrder } from "@point_of_sale/app/models/pos_order";

patch(PosOrder.prototype, {
    serializeForORM(opts = {}) {
        const data = super.serializeForORM(opts);
        const rate = this.config?.pos_dual_currency_rate || 0;
        const dualCurrencyId = Array.isArray(this.config?.dual_currency_id)
            ? this.config.dual_currency_id[0]
            : this.config?.dual_currency_id;

        data.pos_dual_currency_rate = rate;
        data.dual_currency_id = dualCurrencyId || false;

        return data;
    },
});