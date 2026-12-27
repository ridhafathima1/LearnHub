from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth.decorators import login_required,permission_required
from courses.models import Course
from .models import Learningmaterials
from django.db import transaction
from django.contrib import messages
from .forms import materialFormset
from django.http import HttpResponseForbidden
from enrollments.models import Enrollment
@login_required
def course_materials(request,course_id):
    course=get_object_or_404(Course,id=course_id)
    is_instructor=course.instructor == request.user
    is_admin=(
        request.user.is_superuser or request.user.groups.filter(name='admin').exists()
    )
    is_enrolled=Enrollment.objects.filter(
        student=request.user,
        course=course
    ).exists()
    if not (is_instructor or is_admin or is_enrolled):
        return HttpResponseForbidden(
            "you must enroll in this course to acces its materials.")
        
    materials=Learningmaterials.objects.filter(course=course)
    return render(request,'course_materials.html',{
        'course':course,
        'materials':materials
    })
@login_required
@permission_required('courses.change_course',raise_exception=True)
def manage_materials(request,course_id):
    course=get_object_or_404(Course,id=course_id)
    if course.instructor != request.user:
        return HttpResponseForbidden("you cannot manage materials for another instructors course.")
    if request.method=='POST':
        formset=materialFormset(
            request.POST,
            request.FILES,
            instance=course
        )
        if formset.is_valid():
            try:
                with transaction.atomic():
                    formset.save()
                messages.success(
                    request,
                    'leaning materials saved succcessfully'
                )
                return redirect('course_materials',course_id=course.id)
            except Exception:
                messages.error(
                    request,
                    'something went wrong while saving materials.'
                )
    else:
        formset=materialFormset(instance=course)
    return render(request,'manage_materials.html',{
        'course':course,
        'formset':formset
    })