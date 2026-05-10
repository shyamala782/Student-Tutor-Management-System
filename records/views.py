from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Q
from .models import Student, SemesterResult, Attendance, Achievement, Tutor, Department
from .forms import StudentForm, SemesterResultForm, AttendanceForm, AchievementForm, AssignStudentsForm, DepartmentForm, TutorForm
from django.contrib.auth.models import User

# Admin check
def is_admin(user):
    return user.is_superuser

# Home redirect
def home(request):
    return redirect('student_list')

# ---------------- Student ----------------
@login_required
def student_list(request):
    q = request.GET.get('q','')
    if request.user.is_superuser:
        qs = Student.objects.all()
    else:
        try:
            tutor = request.user.tutor
            qs = Student.objects.filter(tutor=tutor)
        except:
            qs = Student.objects.none()
    if q:
        qs = qs.filter(Q(roll_no__icontains=q) | Q(id__iexact=q) |
                       Q(first_name__icontains=q) | Q(last_name__icontains=q))
    context = {'students': qs.order_by('roll_no'), 'q': q}
    return render(request, 'records/student_list.html', context)

@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    sem_results = student.semester_gpa_list()
    attendance = student.attendance_set.all()[:20]
    achievements = student.achievement_set.all()[:20]
    return render(request, 'records/student_detail.html', {
        'student': student,
        'sem_results': sem_results,
        'attendance': attendance,
        'achievements': achievements
    })

@login_required
def student_add(request):
    if not request.user.is_superuser:
        messages.error(request, 'Only admin can add students.')
        return redirect('student_list')
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,'Student created successfully')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'records/student_form.html', {'form':form, 'title':'Add Student'})

@login_required
def student_edit(request, pk):
    if not request.user.is_superuser:
        messages.error(request,'Only admin can edit students.')
        return redirect('student_list')
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request,'Student updated')
            return redirect('student_detail', pk=student.pk)
    else:
        form = StudentForm(instance=student)
    return render(request, 'records/student_form.html', {'form':form, 'title':'Edit Student'})

@login_required
def student_delete(request, pk):
    if not request.user.is_superuser:
        messages.error(request,'Only admin can delete students.')
        return redirect('student_list')
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request,'Student deleted')
        return redirect('student_list')
    return render(request, 'records/student_confirm_delete.html', {'student':student})

# ---------------- Semester ----------------
@login_required
def add_semester(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if not (request.user.is_superuser or (hasattr(request.user,'tutor') and student.tutor==request.user.tutor)):
        messages.error(request,'No permission')
        return redirect('student_detail', pk=pk)
    if request.method == 'POST':
        form = SemesterResultForm(request.POST)
        if form.is_valid():
            sr = form.save(commit=False)
            sr.student = student
            sr.save()
            messages.success(request,'Semester GPA added')
            return redirect('student_detail', pk=pk)
    else:
        form = SemesterResultForm()
    return render(request,'records/generic_form.html',{'form':form,'title':'Add Semester Result'})

# ---------------- Attendance ----------------
@login_required
def add_attendance(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if not (request.user.is_superuser or (hasattr(request.user,'tutor') and student.tutor==request.user.tutor)):
        messages.error(request,'No permission')
        return redirect('student_detail', pk=pk)
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            at = form.save(commit=False)
            at.student = student
            at.save()
            messages.success(request,'Attendance added')
            return redirect('student_detail', pk=pk)
    else:
        form = AttendanceForm()
    return render(request,'records/generic_form.html',{'form':form,'title':'Add Attendance'})

# ---------------- Achievement ----------------
@login_required
def add_achievement(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if not (request.user.is_superuser or (hasattr(request.user,'tutor') and student.tutor==request.user.tutor)):
        messages.error(request,'No permission')
        return redirect('student_detail', pk=pk)
    if request.method == 'POST':
        form = AchievementForm(request.POST)
        if form.is_valid():
            ac = form.save(commit=False)
            ac.student = student
            ac.save()
            messages.success(request,'Achievement added')
            return redirect('student_detail', pk=pk)
    else:
        form = AchievementForm()
    return render(request,'records/generic_form.html',{'form':form,'title':'Add Achievement'})

# ---------------- Assign Students ----------------
@login_required
@user_passes_test(is_admin)
def assign_students(request):
    if request.method == 'POST':
        form = AssignStudentsForm(request.POST)
        if form.is_valid():
            tutor = form.cleaned_data['tutor']
            students = form.cleaned_data['students']
            students.update(tutor=tutor)
            messages.success(request,'Assigned students to tutor')
            return redirect('assign_students')
    else:
        form = AssignStudentsForm()
    return render(request,'records/assign_students.html',{'form':form})

# ---------------- Manage Departments ----------------
@login_required
@user_passes_test(is_admin)
def department_list(request):
    departments = Department.objects.all()
    return render(request, 'records/department_list.html', {'departments': departments})

@login_required
@user_passes_test(is_admin)
def department_add(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Department added successfully')
            return redirect('department_list')
    else:
        form = DepartmentForm()
    return render(request, 'records/generic_form.html', {'form': form, 'title': 'Add Department'})

@login_required
@user_passes_test(is_admin)
def tutor_list(request):
    tutors = Tutor.objects.all()
    return render(request, 'records/tutor_list.html', {'tutors': tutors})

@login_required
@user_passes_test(is_admin)
def tutor_add(request):
    if request.method == 'POST':
        form = TutorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tutor added successfully')
            return redirect('tutor_list')
    else:
        form = TutorForm()
    return render(request, 'records/generic_form.html', {'form': form, 'title': 'Add Tutor'})