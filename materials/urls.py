from django.urls import path
from . import views
urlpatterns=[
    path('course/<int:course_id>/',views.course_materials,
         name='course_materials'
    ),
    path('manage/<int:course_id>/',
         views.manage_materials,
         name='manage_materials'
    ),
]