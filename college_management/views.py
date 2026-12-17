from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Count
from college.models import Student, Teacher, Department

def home(request):
    return render(request, 'home.html')


def dashboard(request):
    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()
    total_departments = Department.objects.count()
    
    recent_students = (
        Student.objects
        .select_related('department')
        .order_by('-admission_date', '-id')[:5]
    )

    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_departments': total_departments,
        'recent_students': recent_students,
    }
    return render(request, 'dashboard.html', context)