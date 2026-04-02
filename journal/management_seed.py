from django.contrib.auth import get_user_model
from django.utils import timezone

from journal.models import Attendance, Grade, Group, Lesson, Student, Subject


def seed() -> None:
    User = get_user_model()

    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'admin12345')

    ikbo1, _ = Group.objects.get_or_create(name='ИКБО-01-22')
    ikbo2, _ = Group.objects.get_or_create(name='ИКБО-02-22')

    web_dev, _ = Subject.objects.get_or_create(title='Веб-разработка')
    db_subject, _ = Subject.objects.get_or_create(title='Базы данных')
    se_subject, _ = Subject.objects.get_or_create(title='Программная инженерия')

    s1, _ = Student.objects.get_or_create(
        email='ivanov@example.com',
        defaults={'first_name': 'Иван', 'last_name': 'Иванов', 'group': ikbo1},
    )
    s2, _ = Student.objects.get_or_create(
        email='petrova@example.com',
        defaults={'first_name': 'Анна', 'last_name': 'Петрова', 'group': ikbo1},
    )
    s3, _ = Student.objects.get_or_create(
        email='sidorov@example.com',
        defaults={'first_name': 'Павел', 'last_name': 'Сидоров', 'group': ikbo2},
    )
    s4, _ = Student.objects.get_or_create(
        email='sokolova@example.com',
        defaults={'first_name': 'Мария', 'last_name': 'Соколова', 'group': ikbo2},
    )

    lesson1, _ = Lesson.objects.get_or_create(
        group=ikbo1,
        subject=web_dev,
        date=timezone.datetime(2026, 3, 1).date(),
        topic='Django MVC',
    )
    lesson2, _ = Lesson.objects.get_or_create(
        group=ikbo1,
        subject=db_subject,
        date=timezone.datetime(2026, 3, 2).date(),
        topic='Нормализация',
    )
    lesson3, _ = Lesson.objects.get_or_create(
        group=ikbo2,
        subject=web_dev,
        date=timezone.datetime(2026, 3, 3).date(),
        topic='REST API',
    )
    lesson4, _ = Lesson.objects.get_or_create(
        group=ikbo2,
        subject=se_subject,
        date=timezone.datetime(2026, 3, 4).date(),
        topic='Архитектурные паттерны',
    )

    Attendance.objects.update_or_create(
        student=s1,
        lesson=lesson1,
        defaults={'status': Attendance.Status.PRESENT},
    )
    Attendance.objects.update_or_create(
        student=s2,
        lesson=lesson1,
        defaults={'status': Attendance.Status.ABSENT},
    )
    Attendance.objects.update_or_create(
        student=s1,
        lesson=lesson2,
        defaults={'status': Attendance.Status.EXCUSED},
    )
    Attendance.objects.update_or_create(
        student=s2,
        lesson=lesson2,
        defaults={'status': Attendance.Status.PRESENT},
    )
    Attendance.objects.update_or_create(
        student=s3,
        lesson=lesson3,
        defaults={'status': Attendance.Status.PRESENT},
    )
    Attendance.objects.update_or_create(
        student=s4,
        lesson=lesson4,
        defaults={'status': Attendance.Status.EXCUSED},
    )

    Grade.objects.update_or_create(
        student=s1,
        lesson=lesson1,
        defaults={'value': 5, 'comment': 'Отлично'},
    )
    Grade.objects.update_or_create(
        student=s2,
        lesson=lesson1,
        defaults={'value': 3, 'comment': 'Нужно доработать'},
    )
    Grade.objects.update_or_create(
        student=s1,
        lesson=lesson2,
        defaults={'value': 4, 'comment': 'Хорошо'},
    )
    Grade.objects.update_or_create(
        student=s3,
        lesson=lesson3,
        defaults={'value': 5, 'comment': 'Отличная работа'},
    )
    Grade.objects.update_or_create(
        student=s4,
        lesson=lesson4,
        defaults={'value': 4, 'comment': 'Уверенный ответ'},
    )