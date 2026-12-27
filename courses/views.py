from django.http import HttpResponseForbidden
from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth.decorators import permission_required
from .models import Course
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import Courseform
from django.core.paginator import Paginator
@login_required
def course_list(request):
    courses=Course.objects.select_related('instructor').prefetch_related('students').order_by('id')
    paginator=Paginator(courses,3)
    page_number=request.GET.get('page')
    page_obj=paginator.get_page(page_number)
    return render (request,'course_list.html',{
        'courses':page_obj,
        'page_obj':page_obj
    })
@login_required
def course_detail(request,id):
    course=get_object_or_404(Course,id=id)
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
@login_required
@permission_required('courses.add_course',raise_exception=True)
def create_course(request):
    if request.method=='POST':
        form=Courseform(request.POST)
        if form.is_valid():
            course=form.save(commit=False)
            course.instructor=request.user
            course.save()
            messages.success(
                request,
                'course created succefully!'
            )
            return redirect('course_list')
    else:
        form=Courseform()
    return render(request,'course_form.html',{
        'form':form
    })
@login_required
@permission_required('courses.change_course',raise_exception=True)
def update_course(request,id):
    course=get_object_or_404(Course,id=id)
    if course.instructor != request.user:
        return HttpResponseForbidden("you cannot uodate this course")
    if request.method == 'POST':
        form=Courseform(request.POST,instance=course)
        if form.is_valid():
            form.save()
            messages.success(request,'Course updated successfully!')
            return redirect ('course_list')
    else:
        form=Courseform(instance=course)
    return render(request,'course_form.html',{
        'form':form
    })
@login_required
@permission_required('courses.delete_course',raise_exception=True)
def delete_course(request,id):
    course=get_object_or_404(Course,id=id)
    if course.instructor != request.user:
        return HttpResponseForbidden("you cannot delete this course")
    if request.method=='POST':
        course.delete()
        messages.success(request,'Course deleted successfully!')
        return redirect('course_list')
    return render(request,'delete_course.html',{
        'course':course
    })
def test_exception(request):
    raise Exception("testing custom exception middleware")
