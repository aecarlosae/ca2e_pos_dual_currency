import { PaymentScreen } from "@point_of_sale/app/screens/payment_screen/payment_screen";
import { patch } from "@web/core/utils/patch";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { _t } from "@web/core/l10n/translation";
import { formatCurrency } from "@web/core/currency";

patch(PaymentScreen.prototype, {
    getSecondaryTotalDue(totalDue) {
        const rate = this.pos.config.pos_dual_currency_rate;
        if (!rate) return 0;

        return formatCurrency(totalDue * rate, this.pos.config.dual_currency_id);
    },

    validateOrderRemainingDue() {
        if (this.currentOrder.remainingDue <= 0) {
            this.dialog.add(AlertDialog, {
                title: _t("Payment Limit Reached"),
                body: _t("You cannot add more payment lines because the remaining due is zero or less."),
            });
            return true;
        }
        return false;
    },

    /**
     * @override PaymentScreen.addNewPaymentLine
     */
    async addNewPaymentLine(paymentMethod) {
        if (this.validateOrderRemainingDue()) {
            return;
        }

        super.addNewPaymentLine(paymentMethod);
    },

    /**
     * @override PaymentScreen.updateSelectedPaymentline
     * @description:
     * ODOO 19 CORE BUG FIX / OVERRIDE - Detected by Carlos Espinoza on 2026-09-23:
     * ----------------------------------------------------------------------------------
     * ISSUE:
     * In default Odoo 19, `updateSelectedPaymentline` uses `this.payment_methods_from_config` 
     * to verify if the register has ANY cash payment method configured (`hasCashPaymentMethod`).
     * 
     * If at least one cash method exists in the POS config, Odoo skips capping the line amount.
     * This allows cashiers to enter overpayments on NON-CASH payment methods (e.g., Credit Card, 
     * Digital Payments), resulting in invalid cash change outputs and auto-generated negative 
     * balancing lines in the POS UI.
     * 
     * FIX:
     * We replace the global config check (`hasCashPaymentMethod`) with a specific check 
     * on the active payment line (`isSelectedLineCash`).
     * 
     * - If the active line is NON-CASH: Caps `amount` to `remainingDue + line.amount` and 
     *   triggers `showMaxValueError()`.
     * - If the active line IS CASH: Permits overpayment so the POS can calculate standard cash change.
     * ----------------------------------------------------------------------------------
     */
    updateSelectedPaymentline(amount = false) {
        if (this.paymentLines.every((line) => line.paid)) {
            this.currentOrder.addPaymentline(this.payment_methods_from_config[0]);
        }
        if (!this.selectedPaymentLine) {
            return;
        }

        if (amount === false) {
            if (this.numberBuffer.get() === null) {
                amount = null;
            } else if (this.numberBuffer.get() === "") {
                amount = 0;
            } else {
                amount = this.numberBuffer.getFloat();
            }
        }

        const selectedLine = this.selectedPaymentLine;
        const payment_terminal = selectedLine.payment_method_id.payment_terminal;

        // Check if the SPECIFIC SELECTED METHOD is cash
        const isSelectedLineCash =
            selectedLine.payment_method_id.is_cash_count ||
            selectedLine.payment_method_id.type === "cash";

        // Calculate max allowed amount for this line before overpaying
        const maxAllowed = this.currentOrder.remainingDue + selectedLine.amount;

        // Block overpayment ONLY if the currently selected method is NOT cash
        if (!isSelectedLineCash && amount !== null && amount > maxAllowed) {
            selectedLine.setAmount(0);
            const cappedAmount = Math.max(0, maxAllowed);
            this.numberBuffer.set(cappedAmount.toString());
            amount = cappedAmount;
            this.showMaxValueError();
        }

        // Disable changing amount on terminal lines with pending/done status
        if (
            payment_terminal &&
            !["pending", "retry"].includes(selectedLine.getPaymentStatus())
        ) {
            return;
        }

        if (amount === null) {
            this.deletePaymentLine(selectedLine.uuid);
        } else {
            selectedLine.setAmount(amount);
        }
    },
});