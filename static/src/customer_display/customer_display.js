import { patch } from "@web/core/utils/patch";
import { CustomerDisplay } from "@point_of_sale/customer_display/customer_display";
import { formatCurrency } from "@web/core/currency";
import { markup } from "@odoo/owl";

patch(CustomerDisplay.prototype, {
    setup() {
        super.setup(...arguments);
    },

    get todayBCVRate() {
        const dual_currency_rate = localStorage.getItem("pos_dual_currency_rate");
        const company_currency_id = localStorage.getItem("company_currency_id");
        return formatCurrency(1 / parseFloat(dual_currency_rate), company_currency_id);
    },

    get dualEquivalencyEveryWhere() {
        return false;
    },

    formatDualCurrency(amountStr) {
        if (!amountStr) {
            return "";
        }

        const dual_currency_rate = localStorage.getItem("pos_dual_currency_rate");
        const dual_currency_id = localStorage.getItem("pos_dual_currency_id");
        const rate = dual_currency_rate ? parseFloat(dual_currency_rate) : 0;

        if (!rate) {
            return amountStr;
        }

        // Clean string: keep numbers, commas, dots, and minus signs
        let cleanStr = amountStr.replace(/[^0-9.,-]/g, "").trim();

        // Handle European/Spanish format (e.g., "1.840,50" or "18,40") vs US format ("1,840.50")
        if (cleanStr.includes(",") && cleanStr.includes(".")) {
            // If comma is after dot, comma is decimal (1.840,50)
            if (cleanStr.lastIndexOf(",") > cleanStr.lastIndexOf(".")) {
                cleanStr = cleanStr.replace(/\./g, "").replace(",", ".");
            } else {
                // Dot is decimal (1,840.50)
                cleanStr = cleanStr.replace(/,/g, "");
            }
        } else if (cleanStr.includes(",")) {
            // Only comma present -> decimal separator (e.g., "18,40")
            cleanStr = cleanStr.replace(",", ".");
        }

        const numericVal = parseFloat(cleanStr);
        if (isNaN(numericVal)) {
            return amountStr;
        }

        const bsAmount = numericVal * rate;
        const bsFormatted = formatCurrency(bsAmount, dual_currency_id);

        return markup(`${amountStr} <span class="fs-6">(${bsFormatted})</span>`);
    },
});