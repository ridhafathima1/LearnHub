from django.shortcuts import render,get_object_or_404
from django.contrib.auth.decorators import login_required
from courses.models import Course
from .models import Learningmaterials
@login_required
def course_materials(request,course_id):
    course=get_object_or_404(Course,id=course_id)
    materials=Learningmaterials.objects.filter(course=course)
    return render(request,'course_materials.html',{
        'course':course,
        'materials':materials
    })