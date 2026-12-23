from django.urls import path
from . import views

urlpatterns = [ 
    path('department/', views.department_list, name = 'department_list'),
    path('department/add/', views.add_department, name = 'add_department'),
    path('department/edit/<int:id>', views.edit_department, name = 'edit_department'),
    path('department/delete/<int:id>', views.delete_department, name = 'delete_department'),
    
    path('teacher/', views.teacher_list, name = 'teacher_list'),
    path('teacher/add/', views.add_teacher, name = 'add_teacher'),
    path('teacher/edit/<int:id>', views.edit_teacher, name = 'edit_teacher'),
    path('teacher/delete/<int:id>', views.delete_teacher, name = 'delete_teacher'),
    
    path('student/',views.StudentListView.as_view(), name='student_list' ),
    path('student/add/', views.StudentCreateView.as_view(), name='add_student'),
    path('student/<int:pk>/', views.StudentDetailView.as_view(), name='detail_student'),
    path('student/edit/<int:pk>/', views.StudentUpdateView.as_view(), name='edit_student'),
    path('student/delete/<int:pk>/', views.StudentDeleteView.as_view(), name='delete_student'),
    
    path('course/',views.CourseListView.as_view(), name='course_list'),
    path('course/add/',views.CourseCreateView.as_view(), name='add_course'),
    path('course/<int:pk>/',views.CourseDetailView.as_view(), name='detail_course'),
    path('course/edit/<int:pk>/',views.CourseUpdateView.as_view(), name='edit_course'),
    path('course/delete/<int:pk>/',views.CourseDeleteView.as_view(), name='delete_course'),
    path('api/course/',views.CourseListAPIView.as_view(), name='api_course_list'),
    path('api/course/<int:pk>/',views.CourseDetailAPIView.as_view(), name='course_detail'),
    
    
    path('subject/', views.SubjectListView.as_view(), name = 'subject_list'),
    path('subject/add/', views.SubjectCreateView.as_view(), name = 'add_subject'),
    path('subject/edit/<int:pk>/', views.SubjectUpdateView.as_view(), name = 'edit_subject'),
    path('subject/delete/<int:pk>/', views.SubjectDeleteView.as_view(), name = 'delete_subject'),
    
    path('enrollment/', views.EnrollmentListView.as_view(), name='enrollment_list'),
    path('enrollment/add/', views.EnrollmentCreateView.as_view(), name = 'add_enrollment'),
    path('enrollment/edit/<int:pk>/', views.EnrollmentUpdateView.as_view(), name = 'edit_enrollment'),
    path('api/enrollment/', views.EnrollmentListAPIView.as_view(), name='api_enrollment_list'),
    path('api/enrollment/<int:pk>/', views.EnrollmentDetailsAPIView.as_view(), name='api_enrollment_details'),
    
    path('attendance/',views.AttendanceListView.as_view(),name='attendance_list'),
    path('attendance/add/',views.AttendanceCreateView.as_view(),name='add_attendance'),
    path('attendance/edit/<int:pk>/',views.AttendanceUpdateView.as_view(),name='edit_attendance'),
    path('attendance/delete/<int:pk>/',views.AttendanceDeleteView.as_view(),name='delete_attendance'),
    path('attendance/reports/',views.AttendanceReportView.as_view(),name='attendance_report'),
]

