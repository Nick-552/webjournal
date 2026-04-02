from django import forms
from .models import Attendance, Grade, Lesson


class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['student', 'lesson', 'status']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-control'}),
            'lesson': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }

    def validate_unique(self):
        pass


class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ['student', 'lesson', 'value', 'comment']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-control'}),
            'lesson': forms.Select(attrs={'class': 'form-control'}),
            'value': forms.NumberInput(attrs={'class': 'form-control', 'min': 2, 'max': 5}),
            'comment': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def validate_unique(self):
        pass


class LessonForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = ['group', 'subject', 'date', 'topic']
        widgets = {
            'group': forms.Select(attrs={'class': 'form-control'}),
            'subject': forms.Select(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'topic': forms.TextInput(attrs={'class': 'form-control'}),
        }