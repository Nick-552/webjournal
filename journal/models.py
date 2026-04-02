from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Avg


class Group(models.Model):
    name = models.CharField(max_length=20, unique=True, verbose_name='Название группы')

    class Meta:
        ordering = ['name']
        verbose_name = 'Группа'
        verbose_name_plural = 'Группы'

    def __str__(self) -> str:
        return self.name


class Student(models.Model):
    first_name = models.CharField(max_length=100, verbose_name='Имя')
    last_name = models.CharField(max_length=100, verbose_name='Фамилия')
    email = models.EmailField(unique=True, verbose_name='Email')
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='students', verbose_name='Группа')

    class Meta:
        ordering = ['last_name', 'first_name']
        verbose_name = 'Студент'
        verbose_name_plural = 'Студенты'

    def __str__(self) -> str:
        return f'{self.last_name} {self.first_name}'

    @property
    def average_grade(self) -> float:
        value = self.grades.aggregate(avg=Avg('value'))['avg']
        return round(value or 0, 2)

    @property
    def attendance_percent(self) -> float:
        total_lessons = Lesson.objects.filter(group=self.group).count()
        present_count = self.attendances.filter(status=Attendance.Status.PRESENT).count()
        return round((present_count / total_lessons) * 100, 2) if total_lessons else 0.0


class Subject(models.Model):
    title = models.CharField(max_length=150, unique=True, verbose_name='Название дисциплины')

    class Meta:
        ordering = ['title']
        verbose_name = 'Дисциплина'
        verbose_name_plural = 'Дисциплины'

    def __str__(self) -> str:
        return self.title


class Lesson(models.Model):
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='lessons', verbose_name='Группа')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='lessons', verbose_name='Дисциплина')
    date = models.DateField(verbose_name='Дата занятия')
    topic = models.CharField(max_length=255, verbose_name='Тема занятия')

    class Meta:
        ordering = ['date', 'subject__title']
        unique_together = ('group', 'subject', 'date', 'topic')
        verbose_name = 'Занятие'
        verbose_name_plural = 'Занятия'

    def __str__(self) -> str:
        return f'{self.subject.title} — {self.group.name} ({self.date})'


class Attendance(models.Model):
    class Status(models.TextChoices):
        ABSENT = 'absent', 'Отсутствовал'
        PRESENT = 'present', 'Присутствовал'
        EXCUSED = 'excused', 'Отсутствовал по уважительной причине'

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendances', verbose_name='Студент')
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='attendances', verbose_name='Занятие')
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.ABSENT,
        verbose_name='Статус'
    )

    class Meta:
        unique_together = ('student', 'lesson')
        ordering = ['lesson__date', 'student__last_name']
        verbose_name = 'Посещаемость'
        verbose_name_plural = 'Посещаемость'

    def clean(self) -> None:
        if self.student.group_id != self.lesson.group_id:
            raise ValidationError('Студент не принадлежит группе занятия.')

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f'{self.student} — {self.lesson}: {self.get_status_display()}'


class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades', verbose_name='Студент')
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='grades', verbose_name='Занятие')
    value = models.PositiveSmallIntegerField(verbose_name='Оценка')
    comment = models.CharField(max_length=255, blank=True, verbose_name='Комментарий')

    class Meta:
        ordering = ['lesson__date', 'student__last_name']
        unique_together = ('student', 'lesson')
        verbose_name = 'Оценка'
        verbose_name_plural = 'Оценки'

    def clean(self) -> None:
        if not 2 <= self.value <= 5:
            raise ValidationError('Оценка должна быть в диапазоне от 2 до 5.')
        if self.student.group_id != self.lesson.group_id:
            raise ValidationError('Студент не принадлежит группе занятия.')

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f'{self.student} — {self.lesson}: {self.value}'
