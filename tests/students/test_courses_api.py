import pytest

from students.models import Course





@pytest.mark.django_db
def test_retrieve(course, student, user):
    courses = course(_quantity=3)
    target_course = courses[0]
    response = user.get(f'/api/v1/courses/{target_course.id}/')
    assert response.status_code == 200
    assert response.json()['id'] == target_course.id


@pytest.mark.django_db
def test_list(course, student, user):
    courses = course(_quantity=10)
    response = user.get(f'/api/v1/courses/')
    assert response.status_code == 200
    assert len(response.json()) == len(courses)
    for i, course in enumerate(response.json()):
        assert course['id'] == courses[i].id


@pytest.mark.django_db
def test_filterid(course, student, user):
    courses = course(_quantity=10)
    target_course = courses[1]
    response = user.get(f'/api/v1/courses/?id={target_course.id}')
    data = response.json()
    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]['id'] == target_course.id


@pytest.mark.django_db
def test_filter_name(course, student, user):
    courses = course(_quantity=10)
    target_course = courses[5]
    response = user.get(f'/api/v1/courses/?name={target_course.name}')
    data = response.json()
    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]['name'] == target_course.name


@pytest.mark.django_db
def test_create(course, student, user):
    courses = course()
    student = student()
    count = Course.objects.count()
    response = user.post('/api/v1/courses/', data={
        'name': courses.name,
        'students': [student.id]}, format='json')
    data = response.json()

    assert response.status_code == 201
    assert Course.objects.count() == count + 1
    assert data['name'] == courses.name
    assert data['students'][0] == student.id

@pytest.mark.django_db
def test_update(course, student, user):
    courses = course(2)
    students = student(3)
    course_our = Course.objects.filter(id=courses[0].id).first()
    course_our.students.add(students[0].id)
    response = user.patch(f'/api/v1/courses/{courses[0].id}/', data={
        'name': courses[1].name,
        'students': [students[1].id]}, format='json')
    data = response.json()

    assert response.status_code == 200
    assert (data['name'] == courses[1].name and
            data['students'][0] == students[1].id)

@pytest.mark.django_db
def test_delete(course, student, user):
    courses = course(3)
    count = Course.objects.count()
    response = user.delete(f'/api/v1/courses/{courses[0].id}/')

    assert response.status_code == 204
    assert Course.objects.count() == count - 1

@pytest.mark.django_db
def test_create_limit(course, student, user, settings):
    courses = course()

    settings.MAX_STUDENTS_PER_COURSE = 2
    students = student(4)
    count = Course.objects.count()
    response = user.post('/api/v1/courses/', data={
        'name': courses.name,
        'students': [student.id for student in students]}, format='json')
    data = response.json()

    assert response.status_code == 400
    assert "Too much" in response.json()['non_field_errors']
