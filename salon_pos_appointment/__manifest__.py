{
    "name": "Salon POS Appointment",
    "version": "1.0.0",
    "summary": "POS extension for salon appointments integrated with Calendar.",
    "description": "Enables POS users to create and view salon appointments using Odoo Calendar.",
    "category": "Point of Sale",
    "author": "Your Name/Company",
    "website": "https://yourcompany.example.com",
    "depends": [
        "point_of_sale",
        "calendar"
    ],
    "data": [
        "security/ir.model.access.csv",
        "views/salon_pos_appointment_menu.xml",
       
    ],
    "assets": {
        "point_of_sale.assets": [
            "salon_pos_appointment/static/src/js/pos_appointment.js",
            "salon_pos_appointment/static/src/xml/pos_appointment_button.xml",
             "salon_pos_appointment/views/pos_appointment_templates.xml",
        ],
    },
    "installable": True,
    "application": False,
    "license": "LGPL-3",
}
