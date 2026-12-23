from .models import *

def dynamic_header_content(request):
    header_content = HeaderContent.objects.first()

    if header_content is None:
        header_content = HeaderContent()

    return {
        'header_content': header_content,
    }
    
def dynamic_footer_content(request):
    footer_content = FooterContent.objects.first()

    if footer_content is None:
        footer_content = FooterContent()

    return {
        'footer_content': footer_content,
    }

def dynamic_student_content(request):
    student_content = StudentContent.objects.first()
    if student_content is None:
        student_content = StudentContent()
    return { 'student_content': student_content}

def dynamic_teacher_content(request):
    teacher_content = TeacherContent.objects.first()
    if teacher_content is None:
        teacher_content = TeacherContent()

    return {
        'teacher_content': teacher_content
    }
    
def dynamic_department_content(request):
    department_content = DepartmentContent.objects.first()

    if department_content is None:
        department_content = DepartmentContent()

    return {
        'department_content': department_content
    }

def dynamic_course_content(request):
    course_content = CourseContent.objects.first()

    if course_content is None:
        course_content = CourseContent()

    return {
        'course_content': course_content
    }

def dynamic_subject_content(request):
    subject_content = SubjectContent.objects.first()

    if subject_content is None:
        subject_content = SubjectContent()

    return {
        'subject_content': subject_content,
    }

def dynamic_enrollment_content(request):
    enrollment_content = EnrollmentContent.objects.first()

    if enrollment_content is None:
        enrollment_content = EnrollmentContent()

    return {
        'enrollment_content': enrollment_content,
    }

def dynamic_attendance_content(request):
    attendance_content = AttendanceContent.objects.first()

    if attendance_content is None:
        attendance_content = AttendanceContent()

    return {
        'attendance_content': attendance_content,
    }  
    
def dynamic_sidebar(request):
    menus = SidebarMenu.objects.filter(is_active=True).order_by('order')

    current_url = request.resolver_match.url_name
    current_menu = None

    for menu in menus:
        related_urls = [url.strip() for url in menu.active_urls.split(',') if url.strip()]
        menu.is_current = (current_url == menu.url_name or current_url in related_urls)

        if menu.is_current:
            current_menu = menu

    return {
        'sidebar_menus': menus,
        'current_menu': current_menu,
    }

def dynamic_dashboard(request):
    settings = DashboardSetting.objects.all()
    dashboard_stats = DashboardStat.objects.filter(is_active=True).order_by('order')

    dashboard_content = { item.content_key: item.content_value for item in settings } #Dict Comprehension
    return {
        'dashboard_content': dashboard_content,
        'dashboard_stats': dashboard_stats,
    }