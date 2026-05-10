from django import forms
from .models import Student, SemesterResult, Attendance, Achievement, Tutor, Department
from django.contrib.auth.models import User

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['roll_no','first_name','last_name','email','department','semester','enrollment_year','tutor','photo']

class SemesterResultForm(forms.ModelForm):
    class Meta:
        model = SemesterResult
        fields = ['semester','gpa']

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['date','present','remarks']
        widgets = {'date': forms.DateInput(attrs={'type':'date'})}

class AchievementForm(forms.ModelForm):
    class Meta:
        model = Achievement
        fields = ['title','description','date']
        widgets = {'date': forms.DateInput(attrs={'type':'date'})}

class AssignStudentsForm(forms.Form):
    tutor = forms.ModelChoiceField(queryset=Tutor.objects.all())
    students = forms.ModelMultipleChoiceField(
        queryset=Student.objects.all(),
        widget=forms.SelectMultiple(attrs={'size':10})
    )

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name']

class TutorForm(forms.ModelForm):
    class Meta:
        model = Tutor
        fields = ['user', 'department', 'designation']
