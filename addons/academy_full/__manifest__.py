{
    'name': 'Academy Full',
    'version': '1.0',
    'summary': 'Academy management module',
    'description': 'Manage students, courses, professors, classrooms',
    'category': 'Education',
    'author': 'Mariem',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/student_views.xml',
        'views/course_views.xml',
        'views/professor_views.xml',
        'views/classroom_views.xml',
    ],
    'installable': True,
    'application': True,
}
