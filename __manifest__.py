{
    'name': 'Custom POS Logo',
    'version': '1.0',
    'category': 'Point of Sale',
    'summary': 'Add custom logo support for POS',
    'author': 'Your Name',
    'depends': ['point_of_sale'],
    'data': [
        'views/pos_config_views.xml',
    ],
    'assets': {
        'point_of_sale.assets': [
            'custom_pos_logo/static/src/xml/pos_logo.xml',
        ],
    },
    'installable': True,
    'application': False,
}
