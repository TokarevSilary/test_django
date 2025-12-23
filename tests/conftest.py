import pytest
from model_bakery import baker

from students.models import Course, Student
from rest_framework.test import APIClient


@pytest.fixture
def user():
    return APIClient()


@pytest.fixture
def student(*args, **kwargs):
    def factory(*args, **kwargs):
        return baker.make(Student, *args, **kwargs)
    return factory


@pytest.fixture
def course(*args, **kwargs):
    def factory(*args, **kwargs):
        return baker.make(Course, *args, **kwargs)
    return factory
