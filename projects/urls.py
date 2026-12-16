from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('student/register/', views.register, name='register'),
    path('student/login/', views.role_login, name='student_login'),
    path('teacher/login/', views.role_login, {'teacher': True}, name='teacher_login'),
    path('logout/', views.sign_out, name='logout'),
    path('student/', views.student_dashboard, name='student_dashboard'),
    path('student/submit/', views.submit_project, name='submit_project'),
    path('teacher/', views.teacher_dashboard, name='teacher_dashboard'),
    path('teacher/review/<int:pk>/', views.review_project, name='review_project'),
    path('presentation/<int:pk>/', views.download_ppt, name='download_ppt'),
]
