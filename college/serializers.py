from rest_framework import serializers
from .models import Course, Enrollment


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = [
            'id',
            'department',
            'course_name',
            'course_code',
            'duration_years',
            'fees',
            'description',
        ] 
        
class EnrollmentSerializer(serializers.ModelSerializer):

    student_name = serializers.CharField(
        source='student.first_name',
        read_only=True
    )

    student_last_name = serializers.CharField(
        source='student.last_name',
        read_only=True
    )

    course_name = serializers.CharField(
        source='course.course_name',
        read_only=True
    )

    class Meta:
        model = Enrollment
        fields = [
            'id',
            'student',
            'student_name',
            'student_last_name',
            'course',
            'course_name',
            'enrollment_date',
            'academic_year'
        ]