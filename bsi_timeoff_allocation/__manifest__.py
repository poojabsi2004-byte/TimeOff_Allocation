{
    'name': 'BSI Timeoff Allocation',
    'version': '1.0',
    'category': 'BSI Timeoff',
    'summary': 'Timeoff allocation',
    'depends': ['base','hr','hr_holidays'],
    'data': [
        'security/ir.model.access.csv',
        'views/timeoff_allocation.xml',
        'wizard/timeoff_allocation.xml',
    ],
    'installable': True,
}
