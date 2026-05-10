from django.db import models
from django.contrib.auth.models import User

class Department(models.Model):
    name = models.CharField(max_length=120)

    def __str__(self):
        return self.name

class Tutor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    designation = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

class Student(models.Model):
    roll_no = models.CharField(max_length=30, unique=True)
    first_name = models.CharField(max_length=120)
    last_name = models.CharField(max_length=120, blank=True)
    email = models.EmailField(blank=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    semester = models.PositiveSmallIntegerField(default=1)
    enrollment_year = models.PositiveSmallIntegerField(null=True, blank=True)
    tutor = models.ForeignKey(Tutor, on_delete=models.SET_NULL, null=True, blank=True, related_name='wards')
    photo = models.ImageField(upload_to='student_photos/', null=True, blank=True)

    def __str__(self):
        return f"{self.roll_no} - {self.first_name} {self.last_name}".strip()

    def cgpa(self):
        results = self.semesterresult_set.all()
        if not results.exists():
            return None
        total = sum([float(r.gpa) for r in results])
        avg = total / results.count()
        return round(avg, 2)

    def semester_gpa_list(self):
        return self.semesterresult_set.order_by('semester')

class SemesterResult(models.Model):
    SEM_CHOICES = [(i, f"Semester {i}") for i in range(1, 9)]
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    semester = models.PositiveSmallIntegerField(choices=SEM_CHOICES)
    gpa = models.DecimalField(max_digits=4, decimal_places=2)

    class Meta:
        unique_together = ('student', 'semester')

    def __str__(self):
        return f"{self.student.roll_no} - Sem {self.semester} : {self.gpa}"

class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateField()
    present = models.BooleanField(default=True)
    remarks = models.CharField(max_length=250, blank=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.student.roll_no} - {self.date} - {'P' if self.present else 'A'}"

class Achievement(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    date = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.student.roll_no} - {self.title}"
