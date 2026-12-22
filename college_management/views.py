from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Count
from college.models import *

def home(request):
    return render(request, 'home.html')


def dashboard(request):
    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()
    total_departments = Department.objects.count()
    total_courses = Course.objects.count()
    recent_students = (Student.objects.select_related('department').order_by('-admission_date', '-id')[:5])
    quick_links = SidebarMenu.objects.filter(is_active=True,show_in_quick_access=True).order_by('quick_access_order')
    recent_activities = ActivityLog.objects.order_by('-created_at')[:5]
    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_departments': total_departments,
        'total_courses': total_courses,
        'recent_students': recent_students,
        'quick_links': quick_links,
        'recent_activities': recent_activities,
    }
    return render(request, 'dashboard.html', context)