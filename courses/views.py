from django.http import HttpResponseForbidden
from django.shortcuts import render,get_object_or_404
from django.contrib.auth.decorators import permission_required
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
@permission_required('courses.can_publish_course',raise_exception=True)
def publish_course(request,id):
    course=get_object_or_404(Course,id=id)
    if course.instructor!=request.user:
        return HttpResponseForbidden("you cannot publish this course")
    return render(request,'publish_course.html',{
        'course':course
    })
