import { ClosePosPopup } from "@point_of_sale/app/components/popups/closing_popup/closing_popup";
import { patch } from "@web/core/utils/patch";
import { formatCurrency } from "@web/core/currency";

patch(ClosePosPopup.prototype, {
    formatMethodAmount(amount, currencyId) {
        // Fallback to session base currency ($) if currencyId isn't explicitly provided
        const targetCurrencyId = currencyId || this.pos.currency.id;
        return formatCurrency(amount, targetCurrencyId);
    }
});