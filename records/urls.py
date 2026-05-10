# records/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Students
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.student_add, name='student_add'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('students/<int:pk>/edit/', views.student_edit, name='student_edit'),
    path('students/<int:pk>/delete/', views.student_delete, name='student_delete'),
    path('students/<int:pk>/add_semester/', views.add_semester, name='add_semester'),
    path('students/<int:pk>/add_attendance/', views.add_attendance, name='add_attendance'),
    path('students/<int:pk>/add_achievement/', views.add_achievement, name='add_achievement'),

    # Assign Students
    path('assign/', views.assign_students, name='assign_students'),

    # Departments
    path('departments/', views.department_list, name='department_list'),
    path('departments/add/', views.department_add, name='department_add'),

    # Tutors
    path('tutors/', views.tutor_list, name='tutor_list'),
    path('tutors/add/', views.tutor_add, name='tutor_add'),

    # Auth
    path('login/', auth_views.LoginView.as_view(template_name='records/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]
