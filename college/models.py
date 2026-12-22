from django.db import models

# ---------------------- Dynamic Templates Model ----------------------

class DashboardSetting(models.Model):
    section = models.CharField(max_length=100)
    content_key = models.CharField(max_length=100, unique=True)
    content_value = models.TextField()

    class Meta:
        verbose_name = "Dashboard Setting"
        verbose_name_plural = "Dashboard Settings"

    def __str__(self):
        return self.section + " - " + self.content_key

class DashboardStat(models.Model):
    title = models.CharField(max_length=100)
    stat_key = models.CharField(max_length=100, unique=True)
    description = models.CharField(max_length=200)
    icon = models.CharField(max_length=50)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title
    
class SidebarMenu(models.Model):
    title = models.CharField(max_length=100)
    url_name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    description = models.CharField(max_length=200,blank=True)
    show_in_quick_access = models.BooleanField(default=False)
    quick_access_order = models.PositiveIntegerField(default=0)
    active_urls = models.TextField( blank=True, help_text="Enter related URL names separated by commas.")
    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title

# ---------------------- Feature Model ----------------------
class Department(models.Model):
    department_name = models.CharField(max_length=100)
    department_code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.department_code} - {self.department_name}"


class Teacher(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='teachers')

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    qualification = models.CharField(max_length=100)
    joining_date = models.DateField()

    def __str__(self): 
        return f"{self.first_name} {self.last_name}"


class Student(models.Model):
    GENDER_CHOICE = [
        ('Male', 'male'),
        ('Female', 'female'),
        ('Other', 'other')
    ]   

    department = models.ForeignKey(Department, on_delete= models.PROTECT, related_name = "students")

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICE)
    date_of_birth = models.DateField()
    admission_date = models.DateField()
    address = models.TextField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Course(models.Model):
    department = models.ForeignKey(Department,on_delete=models.CASCADE,related_name='courses')

    course_name = models.CharField(max_length=100)
    course_code = models.CharField(max_length=20, unique=True)
    duration_years = models.PositiveIntegerField()
    fees = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.course_name

class Subject(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='subjects')
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, related_name='subjects')

    subject_name = models.CharField(max_length=100)
    subject_code = models.CharField(max_length=20, unique=True)
    credits = models.PositiveIntegerField()

    def __str__(self):
        return self.subject_name

class Enrollment(models.Model):
    student = models.ForeignKey(Student,on_delete=models.CASCADE,related_name='enrollments')
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name='enrollments')

    enrollment_date = models.DateField()
    academic_year = models.CharField(max_length=20)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'course'],
                name='unique_student_course'
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.course}"

class Attendance(models.Model):
    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Late', 'Late'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_records')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='attendance_records')
    attendance_date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'subject', 'attendance_date'],
                name='unique_student_subject_attendance_date'
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.subject} - {self.status}"
    
class ActivityLog(models.Model):
    STATUS_CHOICES = [
        ('Completed', 'Completed'),
        ('Pending', 'Pending'),
        ('Failed', 'Failed'),
    ]
    activity_type = models.CharField(max_length=100)
    description = models.CharField(max_length=255)

    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='Completed'    )
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.activity_type