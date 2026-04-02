from django.urls import path
from . import views

app_name = 'journal'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('students/', views.students_page, name='students'),
    path('api/students/', views.api_students, name='api_students'),
    path('api/attendance-matrix/', views.api_attendance_matrix, name='api_attendance_matrix'),
    path('api/grades-matrix/', views.api_grades_matrix, name='api_grades_matrix'),
    path('lessons/create/', views.create_lesson, name='create_lesson'),
    path('attendance/create/', views.create_attendance, name='create_attendance'),
    path('grades/create/', views.create_grade, name='create_grade'),
]