
import os
import django

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'college_management.settings'
)

django.setup()

from college.models import Course, Department

departments = {
    department.department_name.lower(): department
    for department in Department.objects.all()
}

courses_data = [
    ('Computer Science', 'Bachelor of Computer Applications', 'BCA', 3, 45000, 'Undergraduate program in computer applications and software development.'),
    ('Computer Science', 'Master of Computer Applications', 'MCA', 2, 80000, 'Postgraduate program focused on advanced computing and application development.'),
    ('Computer Science', 'B.Sc. Computer Science', 'BSC-CS', 3, 40000, 'Undergraduate program covering computer science fundamentals.'),
    ('Computer Science', 'Diploma in Computer Engineering', 'DCE', 3, 30000, 'Diploma program in computer hardware and software technologies.'),
    ('Information Technology', 'B.Sc. Information Technology', 'BSC-IT', 3, 42000, 'Undergraduate program in information technology.'),
    ('Information Technology', 'M.Sc. Information Technology', 'MSC-IT', 2, 65000, 'Postgraduate program in advanced information technology.'),
    ('Information Technology', 'Diploma in Information Technology', 'DIT', 3, 28000, 'Diploma program covering IT fundamentals.'),
    ('Commerce', 'Bachelor of Commerce', 'BCOM', 3, 25000, 'Undergraduate program in accounting, finance and commerce.'),
    ('Commerce', 'Master of Commerce', 'MCOM', 2, 35000, 'Postgraduate program in commerce and financial management.'),
    ('Commerce', 'Bachelor of Business Administration', 'BBA', 3, 50000, 'Undergraduate program in business administration.'),
    ('Management', 'Master of Business Administration', 'MBA', 2, 120000, 'Postgraduate program in business and management.'),
    ('Management', 'Bachelor of Management Studies', 'BMS', 3, 55000, 'Undergraduate program in management studies.'),
    ('Science', 'Bachelor of Science', 'BSC', 3, 38000, 'Undergraduate program in scientific disciplines.'),
    ('Science', 'Master of Science', 'MSC', 2, 60000, 'Postgraduate program in science.'),
    ('Science', 'Diploma in Laboratory Technology', 'DLT', 2, 32000, 'Diploma program in laboratory techniques and practices.'),
]

created_count = 0
skipped_count = 0

for dept_name, name, code, duration, fees, description in courses_data:

    department = departments.get(dept_name.lower())

    if department:
        course, created = Course.objects.get_or_create(
            course_code=code,
            defaults={
                'department': department,
                'course_name': name,
                'duration_years': duration,
                'fees': fees,
                'description': description,
            }
        )

        if created:
            created_count += 1
        else:
            skipped_count += 1

    else:
        print(f'Department not found: {dept_name}')
        skipped_count += 1

print(f'{created_count} courses created successfully!')
print(f'{skipped_count} courses skipped.')
