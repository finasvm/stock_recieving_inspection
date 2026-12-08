{
    'name': 'Stock Receiving Inspection',
    'version': '18.0.0.1',
    'summary': 'Manage quality inspection and certificates for incoming stock pickings',
    'description': """
Stock Receiving Inspection
==========================
Adds receiving inspection workflows to incoming stock pickings:
- Track inspection records and inspection lines
- Generate and manage inspection certificates
- Configure inspection sequences and access rights
    """,
    'category': 'Inventory/Inventory',
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'depends': [
        'base',
        'stock',
        'hr'
    ],
    'data': [
        # Security (groups first, then access rights)
        # 'security/security.xml',
        'security/ir.model.access.csv',

        # Data
        # 'data/sequence.xml',

        # Views (actions/views before menus)
        # 'views/stock_picking_views.xml',
        'views/stock_inspection_views.xml',
        'views/stock_inspection_menu.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}