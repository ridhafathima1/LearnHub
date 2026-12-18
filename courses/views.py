from django.shortcuts import render
from .models import Course
from django.contrib.auth.decorators import login_required
@login_required
def course_list(request):
    courses=Course.objects.all()
    return render (request,'course_list.html',{
        'courses':courses
    })
@login_required
def course_detail(request,id):
    course=Course.objects.get(id=id)
    return render(request,'course_detail.html',{
        'course':course
    })