{
    'name': "Clinical",
    'version': "18.0.1.1",
    'summary': """Clinical""",
    'description': """Custom""",
    'author': "Ignacio Gonzalez",
    'category': "Salud",
    'sequence': 4,
        'data': [
        'security/ir.model.access.csv',
        'views/clinical_turnos_views.xml',
        'views/clinical_historia_pacientes_views.xml',
        'views/clinical_profesional_views.xml',
        'views/clinical_menus.xml',
    ],
    'application': True,
    'installable' : True,
}