
import os
import django

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'college_management.settings'
)
django.setup()

from django.db.models import Count, F
from college.models import (
    Department, Teacher, Student, Course,
    Subject, Enrollment, Attendance, ActivityLog
)

models = [
    ('Departments', Department),
    ('Teachers', Teacher),
    ('Students', Student),
    ('Courses', Course),
    ('Subjects', Subject),
    ('Enrollments', Enrollment),
    ('Attendance', Attendance),
    ('Activity Logs', ActivityLog),
]

print("\n========== RECORD COUNTS ==========")

for name, model in models:
    print(f"{name}: {model.objects.count()}")

print("\n========== DEPARTMENT-WISE DATA ==========")

for department in Department.objects.annotate(
    teacher_count=Count('teachers', distinct=True),
    student_count=Count('students', distinct=True),
    course_count=Count('courses', distinct=True)
):
    print(
        f"{department.department_name}: "
        f"Teachers={department.teacher_count}, "
        f"Students={department.student_count}, "
        f"Courses={department.course_count}"
    )

print("\n========== RELATIONSHIP CHECKS ==========")

print(
    "Students without enrollment:",
    Student.objects.filter(enrollments__isnull=True).count()
)

print(
    "Students without attendance:",
    Student.objects.filter(attendance_records__isnull=True).count()
)

print(
    "Enrollments with department mismatch:",
    Enrollment.objects.exclude(
        student__department=F('course__department')
    ).count()
)

print(
    "Subjects with teacher from another department:",
    Subject.objects.exclude(
        teacher__department=F('course__department')
    ).exclude(teacher__isnull=True).count()
)

print("\n========== ATTENDANCE STATUS ==========")

for item in Attendance.objects.values('status').annotate(
    total=Count('id')
).order_by('status'):
    print(f"{item['status']}: {item['total']}")

print("\n========== VERIFICATION COMPLETED ==========")
