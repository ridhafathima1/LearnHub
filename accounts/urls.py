from django.urls import path
from . import views
urlpatterns=[
    path('',views.egister,name='register')
]