from django.urls import path
from . import views
urlpatterns=[
    path('',views.course_list,name='course_list'),
    path('<int:id>/',views.course_detail,name='course_detail'),
    path('publish/<int:id>/', views.publish_course, name='publish_course'),
    path('create/',views.create_course,name='create_course'),
    path('test-exception/',views.test_exception,name='test_eception'),
    path('update/<int:id>/',views.update_course,name='update_course'),
    path('delete/<int:id>/',views.delete_course,name='delete_course'),
]
