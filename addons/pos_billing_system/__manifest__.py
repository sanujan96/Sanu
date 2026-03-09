# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'POS Billing System',
    'version': '1.0.0',
    'category': 'Sales/Point of Sale',
    'summary': 'Improved billing and payment follow-up for POS orders',
    'depends': ['point_of_sale', 'account'],
    'data': [
        'views/pos_order_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
