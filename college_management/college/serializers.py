from rest_framework import serializers
from .models import Course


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
        