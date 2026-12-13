{
    'name': 'Mobile Projects',
    'version': '19.0.1.0.1',
    'summary': 'My tasks in the MobileDoo app: a timer that logs the time spent, and done in one tap',
    'category': 'Services/Project',
    'author': 'MobileDoo',
    'license': 'LGPL-3',
    'website': 'https://mobiledoo.pages.dev/',
    'images': ['static/description/banner.png'],
    'depends': ['mobile_connector', 'hr_timesheet'],
    'data': ['security/ir.model.access.csv', 'security/security.xml'],
    'installable': True,
    'auto_install': True,
}
