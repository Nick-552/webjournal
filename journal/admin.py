from django.contrib import admin
from .models import Attendance, Grade, Group, Lesson, Student, Subject


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'group', 'email', 'average_grade', 'attendance_percent')
    list_filter = ('group',)
    search_fields = ('last_name', 'first_name', 'email')


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title',)


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('date', 'subject', 'group', 'topic')
    list_filter = ('group', 'subject', 'date')
    search_fields = ('topic',)


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'lesson', 'status')
    list_filter = ('status', 'lesson__group', 'lesson__subject')
    search_fields = ('student__last_name', 'student__first_name')


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('student', 'lesson', 'value', 'comment')
    list_filter = ('lesson__subject', 'lesson__date', 'student__group')
    search_fields = ('student__last_name', 'student__first_name', 'comment')