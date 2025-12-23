from django.conf import settings
from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from students.models import Course


class CourseSerializer(serializers.ModelSerializer):

    class Meta:
        model = Course
        fields = ("id", "name", "students")

    def validate(self, data):
        student_count =  data.get("students", [])
        max_student =settings.MAX_STUDENTS_PER_COURSE
        if len(student_count) >= max_student:
            raise ValidationError("Too much")
        return data

