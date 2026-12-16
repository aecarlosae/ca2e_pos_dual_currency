import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";

patch(PosStore.prototype, {
    async setup() {
        await super.setup(...arguments);
        // Store rate in browser local storage for Customer Display to access
        localStorage.setItem("pos_dual_currency_rate", this.config?.pos_dual_currency_rate.toString());
        localStorage.setItem("pos_dual_currency_id", this.config?.dual_currency_id);
        localStorage.setItem("company_currency_id", this.company.currency_id.id);
    },
});