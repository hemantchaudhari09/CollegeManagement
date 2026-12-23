from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import *
from .models import *
from django.db.models import Q, Count
from django.urls import reverse_lazy
from django.views.generic import (ListView, CreateView, DetailView, UpdateView, DeleteView, TemplateView)
from rest_framework.pagination import PageNumberPagination
from django.core.paginator import Paginator


#----------------- REST API -----------------
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import CourseSerializer, EnrollmentSerializer

#----------------- DEPARTMENT CRUD ----------------- 
def add_department(request):
    if request.method == 'POST':
        form  = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Department added successfully!")
        return redirect('add_department')
    else:
        form = DepartmentForm()
    return render(request, 'college/departments/add.html', {'form':form})

def edit_department(request, id):
    department = get_object_or_404(Department, id=id)

    if request.method == "POST":
        department.department_name = request.POST.get('department_name')
        department.department_code = request.POST.get('department_code')
        department.description = request.POST.get('description')

        department.save()

        messages.success(request, "Department updated successfully!")
        return redirect('department_list')
    context = {
        'department': department
    }
    return render(request, 'college/departments/edit.html', context)

def delete_department(request, id):
    if request.method == 'POST':
        department = get_object_or_404(Department, id=id)
        department.delete()
        messages.success(request, "Department deleted successfully.")
    return redirect('department_list')

def department_list(request):
    departments = Department.objects.all().order_by('id')
    search_query = request.GET.get('search', '').strip()
    if search_query:
        departments = departments.filter(
            Q(department_name__contains = search_query)|
            Q(department_code__contains = search_query)
        )        
        
    paginator = Paginator(departments, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    context = {
        'departments': page_obj.object_list,
        'search_query':search_query,
        'page_obj':page_obj,
    }
    return render(request, 'college/departments/department_list.html', context)

#----------------- TEACHER CRUD ----------------- 
def add_teacher(request):
    if request.method == "POST":
        form = TeacherForm(request.POST)
        
        if form.is_valid():
            form.save()
            messages.success(request, "Teacher added successfully!")
            return redirect('add_teacher')
    else:
        form = TeacherForm()
    
    context = {
        'form': form,
        'active_menu': 'teachers'
    }
    return render(request, 'college/teachers/add.html', context)

def teacher_list(request):
    teachers = Teacher.objects.select_related('department').all().order_by('id')
    search_query = request.GET.get('search', '').strip()
    
    if search_query:
        teachers = teachers.filter(
            Q(first_name__contains=search_query) |
            Q(last_name__contains=search_query) |
            Q(email__contains=search_query) |
            Q(phone__contains=search_query) |
            Q(department__department_name__contains=search_query) |
            Q(department__department_code__contains=search_query)
        )
    
    paginator = Paginator(teachers, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    
    context = {
        'teachers': page_obj.object_list,
        'search_query': search_query,
        'page_obj':page_obj,
    }
    return render(request, 'college/teachers/teacher_list.html', context)

def edit_teacher(request, id):
    teacher = get_object_or_404(Teacher, id=id)
     
    if request.method == "POST":
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            messages.success(request, "Teacher updated successfully.")
            return redirect('teacher_list')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = TeacherForm(instance=teacher)

    context = {
        'form': form,
        'teacher': teacher,
    }

    return render(request, 'college/teachers/edit.html', context)

def delete_teacher(request, id):
    if request.method == 'POST':
        teacher = get_object_or_404(Teacher, id=id)
        teacher.delete()
        messages.success(request, "Teacher deleted successfully.")
    return redirect('teacher_list')

#----------------- STUDENT CRUD ----------------- 
class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'college/students/add.html'
    success_url = reverse_lazy('student_list')
    
class StudentListView(ListView):
    model = Student
    template_name = 'college/students/student_list.html'
    context_object_name = 'students'
    paginate_by = 10

    def get_queryset(self):
        queryset = Student.objects.all().order_by('-id')

        search_query = self.request.GET.get('search', '').strip()

        if search_query:
            queryset = queryset.filter(
                Q(first_name__icontains=search_query) |
                Q(last_name__icontains=search_query) |
                Q(email__icontains=search_query) |
                Q(phone__icontains=search_query) |
                Q(department__department_name__icontains=search_query)
            )

        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['search_query'] = self.request.GET.get('search', '').strip()

        return context

class StudentDetailView(DetailView):
    model = Student
    template_name = 'college/students/details.html'
    context_object_name = 'student'
    
class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'college/students/edit.html'
    success_url = reverse_lazy('student_list')

class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'college/students/delete.html'
    success_url = reverse_lazy('student_list')
    
    
#----------------- COURSE CRUD ----------------- 
class CourseCreateView(CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'college/course/add.html'
    success_url = reverse_lazy('course_list')
      
class CourseListView(ListView):
    model = Course
    template_name = 'college/course/course_list.html'
    context_object_name = 'courses'
    paginate_by = 10

    def get_queryset(self):
        queryset = Course.objects.all().order_by('-id')
        search_query = self.request.GET.get('search', '').strip()
        if search_query:
            queryset = queryset.filter(
                Q(course_name__icontains=search_query) |
                Q(course_code__icontains=search_query) |
                Q(duration_years__icontains=search_query) |
                Q(fees__icontains=search_query) 
            )
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '').strip()
        return context

class CourseUpdateView(UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'college/course/edit.html'
    success_url = reverse_lazy('course_list')
    paginate_by = 10
    
class CourseDetailView(DetailView):
    model = Course
    template_name = 'college/course/course_details.html'
    context_object_name = 'courses'

class CourseDeleteView(DeleteView):
    model = Course
    template_name = 'college/course/delete.html'
    context_object_name = 'course'
    success_url = reverse_lazy('course_list')
    
class CourseListAPIView(APIView):
    def get(self, request):
        courses = Course.objects.all()
        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data, status = status.HTTP_200_OK)
    
    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()  
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class CourseDetailAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(Course, pk=pk)
    
    def get(self, request, pk):
        course = self.get_object(pk)
        serializer = CourseSerializer(course)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, pk):
        course = self.get_object(pk)
        serializer = CourseSerializer(course, data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, pk):
        course = self.get_object(pk)
        serializer = CourseSerializer(course, data = request.data, partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        course = self.get_object(pk)
        course.delete()
        return Response({"message": "Course deleted successfully!"},status=status.HTTP_200_OK)
            
#----------------- SUBJECT CRUD ----------------- 
class SubjectCreateView(CreateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'college/subjects/add.html'
    success_url = reverse_lazy('subject_list')

class SubjectListView(ListView):
    model = Student
    template_name = 'college/subjects/subject_list.html'
    context_object_name = 'subjects'
    paginate_by = 10
    
    def get_queryset(self):
            queryset = Subject.objects.all().order_by('-id')
            search_query = self.request.GET.get('search', '').strip()
            if search_query:
                queryset = queryset.filter(
                    Q(subject_name__icontains=search_query) |
                    Q(subject_code__icontains=search_query)  
                )
            return queryset
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '').strip()
        return context


class SubjectUpdateView(UpdateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'college/subjects/edit.html'
    success_url = reverse_lazy('subject_list')
    paginate_by = 10
    
class SubjectDeleteView(DeleteView):
    model = Subject
    template_name = 'college/cousubjects/delete.html'
    context_object_name = 'subjects'
    success_url = reverse_lazy('course_list')

#----------------- ENROLLMENT CRUD ----------------- 
class EnrollmentListAPIView(APIView):
    def get(self, request):
        enrollment = Enrollment.objects.all()
        serializer = EnrollmentSerializer(enrollment, many=True)
        return Response(serializer.data, status = status.HTTP_200_OK)
    
    def post(self, request):
        serializer = EnrollmentSerializer(data = request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    
class EnrollmentDetailsAPIView(APIView):
    def get(self,request,pk):
        enrollment = get_object_or_404(Enrollment, pk = pk)
        serializer = EnrollmentSerializer(enrollment)
        return Response(serializer.data, status = status.HTTP_200_OK)
    
    def put(self,request,pk):
        enrollment = get_object_or_404(Enrollment, pk = pk)
        serializer = EnrollmentSerializer(enrollment, data = request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
            
    def patch(self,request,pk):
        enrollment = get_object_or_404(Enrollment, pk = pk)
        serializer = EnrollmentSerializer(enrollment, data=request.data, partial = True)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        return Response(serializer.errors , status = status.HTTP_400_BAD_REQUEST)

    def delete(self,request,pk):
        enrollment = get_object_or_404(Enrollment, pk = pk)
        enrollment.delete()
        return Response(status = status.HTTP_204_NO_CONTENT)
        
class EnrollmentListView(ListView):
    model = Enrollment
    template_name = 'college/enrollment/enrollment_list.html'
    context_object_name = 'enrollments'
    paginate_by = 10
    
     
class EnrollmentCreateView(CreateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'college/enrollment/add.html'
    success_url = reverse_lazy('enrollment_list')
    
class EnrollmentUpdateView(UpdateView):
    model = Enrollment
    form_class = EnrollmentForm
    success_url = reverse_lazy('enrollment_list')
    paginate_by = 10

#----------------- ATTENDANCE CRUD ----------------- 
class AttendanceListView(ListView):
    model = Attendance
    template_name = 'college/attendance/attendance_list.html'
    context_object_name = 'attendances'
    paginate_by = 10

    def get_queryset(self):
        queryset = Attendance.objects.select_related(
            'student',
            'subject'
        ).order_by('-attendance_date', '-id')

        search_query = self.request.GET.get('search', '').strip()

        if search_query:
            queryset = queryset.filter(
                Q(student__first_name__icontains=search_query) |
                Q(student__last_name__icontains=search_query) |
                Q(subject__subject_name__icontains=search_query) |
                Q(status__icontains=search_query)
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '').strip()
        return context

class AttendanceCreateView(CreateView):
    model = Attendance
    form_class = AttendanceForm
    template_name = 'college/attendance/add.html'
    success_url = reverse_lazy('attendance_list')

    def form_valid(self, form):
        messages.success(
            self.request,
            "Attendance recorded successfully."
        )
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(
            self.request,
            "Unable to record attendance. Please check the form."
        )
        return super().form_invalid(form)


class AttendanceUpdateView(UpdateView):
    model = Attendance
    form_class = AttendanceForm
    template_name = 'college/attendance/edit.html'
    success_url = reverse_lazy('attendance_list')

    def form_valid(self, form):
        messages.success(
            self.request,
            "Attendance updated successfully."
        )
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(
            self.request,
            "Unable to update attendance. Please check the form."
        )
        return super().form_invalid(form)


class AttendanceDeleteView(DeleteView):
    model = Attendance
    success_url = reverse_lazy('attendance_list')

    def form_valid(self, form):
        messages.success(
            self.request,
            "Attendance deleted successfully."
        )
        return super().form_valid(form)


class AttendanceReportView(TemplateView):
    template_name = 'college/attendance/attendance_report.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        attendance_summary = Attendance.objects.aggregate(
            total_records=Count('id'),
            present_count=Count('id', filter=Q(status='Present')),
            absent_count=Count('id', filter=Q(status='Absent')),
            late_count=Count('id', filter=Q(status='Late')),
        )
        total_records = attendance_summary['total_records']
        present_count = attendance_summary['present_count']

        attendance_percentage = (
            (present_count / total_records) * 100
            if total_records > 0 else 0
        )

        context['attendance_summary'] = attendance_summary
        context['attendance_percentage'] = round(
            attendance_percentage, 2
        )

        return context

