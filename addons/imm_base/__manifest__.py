{
    'name': 'Industrial Maintenance - Base',
    'summary': 'Industrial plants and operational areas',
    'version': '19.0.1.0.0',
    'category': 'Industries',
    'author': 'Horacio Zorola',
    'license': 'LGPL-3',

    'depends': [
        'base',
    ],

   'data': [
        'security/ir.model.access.csv',
        'views/plant_views.xml',
        'views/menus.xml',
    ],

    'installable': True,
    'application': True,
    'auto_install': False,
}