from django import forms
from .models import *


class DepartmentForm(forms.ModelForm):

    class Meta:
        model = Department
        fields = [
            'department_name',
            'department_code',
            'description'
        ]

        widgets = {
            'department_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter department name'
            }),
            'department_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter department code'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter description'
            }),
        }

    def clean_department_name(self):
        name = self.cleaned_data.get('department_name')

        if name and name.isdigit():
            raise forms.ValidationError(
                "Department name cannot contain only numbers."
            )

        return name.strip() if name else name

    def clean_department_code(self):
        code = self.cleaned_data.get('department_code')
        return code.strip().upper() if code else code
    
class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = [
            'department',
            'first_name',
            'last_name',
            'email',
            'phone',
            'qualification',
            'joining_date'
        ]

        widgets = {
            'department': forms.Select(attrs={
                'class': 'form-control',
            }),

            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter first name'
            }),

            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter last name'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }),

            'qualification': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter qualification'
            }),

            'joining_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
        
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'department',
            'first_name',
            'last_name',
            'email',
            'phone',
            'gender',
            'date_of_birth',
            'admission_date',
            'address',
        ]

        widgets = {
            'department': forms.Select(attrs={
                'class': 'form-control'
            }),

            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter first name'
            }),

            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter last name'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }),

            'gender': forms.Select(attrs={
                'class': 'form-control'
            }),

            'date_of_birth': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'admission_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter student address'
            }),
        }
        
        
class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = [
            'department',
            'course_name',
            'course_code',
            'duration_years',
            'fees',
            'description'
        ]
        widgets = {
            'department': forms.Select(attrs={
                'class': 'form-control',
            }),

            'course_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course name',
            }),

            'course_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course code',
            }),

            'duration_years': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter duration in years',
                'min': '1',
            }),

            'fees': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course fees',
                'min': '0',
                'step': '0.01',
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course description',
                'rows': 4,
            }),
        }

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = [
            'course',
            'teacher',
            'subject_name',
            'subject_code',
            'credits'
        ]
        widgets = {
            'course': forms.Select(attrs={
                'class': 'form-control',
            }),
            'teacher': forms.Select(attrs={
                'class': 'form-control',
            }),
            'subject_name': forms.TextInput(attrs={
                'class':'form-control',
                'placeholder':'Enter Nubject Name',
            }),
            'subject_code':forms.TextInput(attrs={
                'class':'form-control',
                'placeholder': 'Enter Subject Code',
            }),
            'credits':forms.NumberInput(attrs={
                'class':'form-control',
                'placeholder':'Enter Credits',
            })
        }
        
class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = [
            'student',
            'course',
            'enrollment_date',
            'academic_year'
        ]
        widgets = {
            'student': forms.Select(attrs={
                'class': 'form-control',
            }),
            'course': forms.Select(attrs={
                'class': 'form-control',
            }),
            'enrollment_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'academic_year':forms.DateInput(attrs={
                'class':'form-control',
                'placeholder': 'Enter Academic Year 2025-2026',
            }),          
        }
       


class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = [
            'student',
            'subject',
            'attendance_date',
            'status',
        ]

        widgets = {
            'student': forms.Select(
                attrs={'class': 'form-control'}
            ),
            'subject': forms.Select(
                attrs={'class': 'form-control'}
            ),
            'attendance_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                }
            ),
            'status': forms.Select(
                attrs={'class': 'form-control'}
            ),
        }