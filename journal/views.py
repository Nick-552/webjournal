from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_GET, require_POST

from .forms import AttendanceForm, GradeForm, LessonForm
from .models import Attendance, Grade, Group, Lesson
from .services import attendance_matrix, dashboard_stats, grades_matrix, students_summary


@login_required
@require_GET
def dashboard(request):
    return render(
        request,
        'journal/dashboard.html',
        {
            'groups': Group.objects.all(),
            'stats': dashboard_stats(),
            'lessons': Lesson.objects.select_related('group', 'subject').order_by('-date')[:10],
            'attendance_form': AttendanceForm(),
            'grade_form': GradeForm(),
            'lesson_form': LessonForm(),
        },
    )


@login_required
@require_GET
def students_page(request):
    return render(
        request,
        'journal/students.html',
        {
            'groups': Group.objects.all(),
            'grade_form': GradeForm(),
        }
    )


@login_required
@require_GET
def api_students(request):
    group_id = request.GET.get('group')
    data = students_summary(int(group_id)) if group_id and group_id.isdigit() else students_summary()
    return JsonResponse({'items': data})


@login_required
@require_GET
def api_attendance_matrix(request):
    group_id = request.GET.get('group')
    data = attendance_matrix(int(group_id)) if group_id and group_id.isdigit() else attendance_matrix()
    return JsonResponse(data)


@login_required
@require_GET
def api_grades_matrix(request):
    group_id = request.GET.get('group')
    data = grades_matrix(int(group_id)) if group_id and group_id.isdigit() else grades_matrix()
    return JsonResponse(data)


@login_required
@require_POST
def create_lesson(request):
    form = LessonForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, 'Занятие успешно добавлено.')
    else:
        messages.error(request, f'Не удалось добавить занятие: {form.errors.as_text()}')
    return redirect('journal:dashboard')


@login_required
@require_POST
def create_attendance(request):
    form = AttendanceForm(request.POST)
    if form.is_valid():
        student = form.cleaned_data['student']
        lesson = form.cleaned_data['lesson']
        status = form.cleaned_data['status']

        Attendance.objects.update_or_create(
            student=student,
            lesson=lesson,
            defaults={'status': status},
        )
        messages.success(request, 'Посещаемость успешно обновлена.')
    else:
        messages.error(request, f'Не удалось сохранить посещаемость: {form.errors.as_text()}')

    return redirect('journal:dashboard')


@login_required
@require_POST
def create_grade(request):
    form = GradeForm(request.POST)
    if form.is_valid():
        student = form.cleaned_data['student']
        lesson = form.cleaned_data['lesson']
        value = form.cleaned_data['value']
        comment = form.cleaned_data['comment']

        Grade.objects.update_or_create(
            student=student,
            lesson=lesson,
            defaults={
                'value': value,
                'comment': comment,
            },
        )
        messages.success(request, 'Оценка успешно сохранена.')
    else:
        messages.error(request, f'Не удалось сохранить оценку: {form.errors.as_text()}')

    return redirect('journal:students')