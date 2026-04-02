from django.db.models import Avg

from .models import Attendance, Grade, Group, Lesson, Student, Subject


def dashboard_stats() -> dict:
    return {
        'students_count': Student.objects.count(),
        'groups_count': Group.objects.count(),
        'subjects_count': Subject.objects.count(),
        'lessons_count': Lesson.objects.count(),
        'average_grade': round(Grade.objects.aggregate(avg=Avg('value'))['avg'] or 0, 2),
    }


def students_summary(group_id: int | None = None) -> list[dict]:
    students = Student.objects.select_related('group')
    if group_id:
        students = students.filter(group_id=group_id)

    result = []
    for student in students:
        total_lessons = Lesson.objects.filter(group=student.group).count()
        present_count = student.attendances.filter(status=Attendance.Status.PRESENT).count()
        attendance_percent = round((present_count / total_lessons) * 100, 2) if total_lessons else 0.0

        result.append(
            {
                'id': student.id,
                'full_name': f'{student.last_name} {student.first_name}',
                'group': student.group.name,
                'email': student.email,
                'average_grade': student.average_grade,
                'attendance_percent': attendance_percent,
            }
        )
    return result


def attendance_matrix(group_id: int | None = None) -> dict:
    groups = Group.objects.all()
    if group_id:
        groups = groups.filter(id=group_id)

    lessons = list(
        Lesson.objects.select_related('group', 'subject')
        .filter(group__in=groups)
        .order_by('date', 'subject__title', 'id')
    )

    students = list(
        Student.objects.select_related('group')
        .filter(group__in=groups)
        .order_by('group__name', 'last_name', 'first_name')
    )

    attendance_map = {
        (row.student_id, row.lesson_id): row.status
        for row in Attendance.objects.filter(student__in=students, lesson__in=lessons)
    }

    status_symbol = {
        Attendance.Status.ABSENT: '-',
        Attendance.Status.PRESENT: '+',
        Attendance.Status.EXCUSED: 'У',
    }

    lesson_headers = [
        {
            'id': lesson.id,
            'label': f'{lesson.date.strftime("%d.%m")} | {lesson.subject.title}',
            'group': lesson.group.name,
            'topic': lesson.topic,
        }
        for lesson in lessons
    ]

    rows = []
    for student in students:
        cells = []
        for lesson in lessons:
            if lesson.group_id != student.group_id:
                cells.append({'value': '', 'title': ''})
                continue

            status = attendance_map.get((student.id, lesson.id), Attendance.Status.ABSENT)
            symbol = status_symbol[status]
            title = {
                Attendance.Status.ABSENT: 'Отсутствовал',
                Attendance.Status.PRESENT: 'Присутствовал',
                Attendance.Status.EXCUSED: 'Отсутствовал по уважительной причине',
            }[status]
            cells.append({'value': symbol, 'title': title})

        rows.append(
            {
                'student': f'{student.last_name} {student.first_name}',
                'group': student.group.name,
                'cells': cells,
            }
        )

    return {
        'headers': lesson_headers,
        'rows': rows,
    }


def grades_matrix(group_id: int | None = None) -> dict:
    groups = Group.objects.all()
    if group_id:
        groups = groups.filter(id=group_id)

    lessons = list(
        Lesson.objects.select_related('group', 'subject')
        .filter(group__in=groups)
        .order_by('date', 'subject__title', 'id')
    )

    students = list(
        Student.objects.select_related('group')
        .filter(group__in=groups)
        .order_by('group__name', 'last_name', 'first_name')
    )

    grade_map = {
        (row.student_id, row.lesson_id): row
        for row in Grade.objects.select_related('lesson').filter(student__in=students, lesson__in=lessons)
    }

    lesson_headers = [
        {
            'id': lesson.id,
            'label': f'{lesson.date.strftime("%d.%m")} | {lesson.subject.title}',
            'group': lesson.group.name,
            'topic': lesson.topic,
        }
        for lesson in lessons
    ]

    rows = []
    for student in students:
        cells = []
        for lesson in lessons:
            if lesson.group_id != student.group_id:
                cells.append({'value': '', 'title': ''})
                continue

            grade = grade_map.get((student.id, lesson.id))
            cells.append(
                {
                    'value': str(grade.value) if grade else '',
                    'title': grade.comment if grade and grade.comment else '',
                }
            )

        rows.append(
            {
                'student': f'{student.last_name} {student.first_name}',
                'group': student.group.name,
                'cells': cells,
            }
        )

    return {
        'headers': lesson_headers,
        'rows': rows,
    }