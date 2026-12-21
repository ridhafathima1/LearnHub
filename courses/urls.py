from django.urls import path
from . import views
urlpatterns=[
    path('',views.course_list,name='course_list'),
    path('<int:id>/',views.course_detail,name='course_detail'),
    path('publish/<int:id>/', views.publish_course, name='publish_course'),
    path('permission-test/', views.permission_test, name='permission_test'),
]
