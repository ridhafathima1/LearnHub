from django.urls import path 
from . import views
urlpatterns=[
    path('',views.dashboard_redirect,name='dashboard'),
    path('admin/',views.admin_dashboard,name='admin_dashboard'),
    path('instructor/',views.instructor_dashboard,name='instructor_dashboard'),
    path('student/',views.student_dashboard,name='student_dashboard'),
]