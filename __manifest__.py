{
    "name": "POS Dual Currency",
    "version": "19.0.1.0.0",
    "category": "Sales/Point of Sale",
    "summary": "POS Dual Currency",
    "author": "Carlos Espinoza",
    "depends": ["base", "point_of_sale", "account", "product"],
    "data": [
        "views/res_config_settings_views.xml",
        "data/ir_cron.xml",
        "views/product_template_views.xml",
        'views/sale_order_views.xml',
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "ca2e_pos_dual_currency/static/src/app/components/orderline/orderline.js",
            "ca2e_pos_dual_currency/static/src/app/components/orderline/orderline.xml",
            "ca2e_pos_dual_currency/static/src/app/components/order_display/order_display.js",
            "ca2e_pos_dual_currency/static/src/app/components/order_display/order_display.xml",
            "ca2e_pos_dual_currency/static/src/app/components/popups/closing_popup/closing_popup.js",
            "ca2e_pos_dual_currency/static/src/app/components/popups/closing_popup/closing_popup.xml",
            "ca2e_pos_dual_currency/static/src/app/screens/payment_screen/payment_screen.js",
            "ca2e_pos_dual_currency/static/src/app/screens/payment_screen/payment_screen.xml",
            "ca2e_pos_dual_currency/static/src/app/screens/payment_screen/payment_lines/payment_lines.js",
            "ca2e_pos_dual_currency/static/src/app/screens/payment_screen/payment_lines/payment_lines.xml",
            "ca2e_pos_dual_currency/static/src/app/screens/payment_screen/payment_status/payment_status.js",
            "ca2e_pos_dual_currency/static/src/app/screens/payment_screen/payment_status/payment_status.xml",
            "ca2e_pos_dual_currency/static/src/app/screens/receipt_screen/receipt/order_receipt.js",
            "ca2e_pos_dual_currency/static/src/app/screens/receipt_screen/receipt/order_receipt.xml",
            "ca2e_pos_dual_currency/static/src/app/screens/receipt_screen/receipt_screen.js",
            'ca2e_pos_dual_currency/static/src/app/components/navbar/navbar.js',
            'ca2e_pos_dual_currency/static/src/app/components/navbar/navbar.xml',
            # To save dual currency data in pos_order and pos_payment models
            "ca2e_pos_dual_currency/static/src/app/models/pos_order.js",
            "ca2e_pos_dual_currency/static/src/app/models/pos_payment.js",
            # services to make rate available for customer display in bundle point_of_sale.customer_display_assets
            "ca2e_pos_dual_currency/static/src/app/services/pos_store.js",
            "ca2e_pos_dual_currency/static/src/app/components/product_card/product_card.xml",
            "ca2e_pos_dual_currency/static/src/app/components/product_card/product_card.js",
        ],
        'point_of_sale.customer_display_assets': [
            'ca2e_pos_dual_currency/static/src/customer_display/customer_display.js',
            'ca2e_pos_dual_currency/static/src/customer_display/customer_display.xml',
        ],
    },
    "installable": True,
    "application": False,
    "license": "OPL-1"
}