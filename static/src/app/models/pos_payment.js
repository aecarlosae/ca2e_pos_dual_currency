import { patch } from "@web/core/utils/patch";
import { PosPayment } from "@point_of_sale/app/models/pos_payment";

patch(PosPayment.prototype, {
    serializeForORM(opts = {}) {
        const data = super.serializeForORM(opts);
        const rate = this.order_id?.config?.pos_dual_currency_rate || this.pos?.config?.pos_dual_currency_rate || 0;

        data.pos_dual_currency_rate = rate;
        data.amount_dual_currency = (this.amount || 0) * rate;

        return data;
    },
});