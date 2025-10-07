# custom_pos_button/__manifest__.py
{
    'name': 'POS Custom Button',
    'version': '18.0.1.0.0',
    'category': 'Point of Sale',
    'depends': ['point_of_sale'],
    'assets': {
    'point_of_sale._assets_pos': [
        'custom_pos/static/src/control_buttons/custom_button.xml',
        'custom_pos/static/src/control_buttons/custom_button.js',

        'custom_pos/static/src/js/patch_control_buttons.js',
        'custom_pos/static/src/xml/patch_control_buttons.xml',
    ],
},
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}