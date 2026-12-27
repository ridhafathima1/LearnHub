from django.shortcuts import redirect,get_object_or_404,render
from django.contrib.auth.decorators import login_required,permission_required
from accounts.views import student_required
from courses.models import Course
from .models import Enrollment
from django.http import HttpResponse
from django.contrib import messages
@login_required
@student_required
def enroll_course(request,course_id):
    course=get_object_or_404(Course,id=course_id)
    enrollment,created=Enrollment.objects.get_or_create(
        student=request.user,
        course=course
    )
    if created:
        messages.success(request,'succefully enrolled in this course!')
    else:
        messages.info(request,'you are enrolled in this course')
    return redirect('student_dashboard')
@login_required
@permission_required(
    'courses.can_manage_enrollments',
    raise_exception=True
)
def manage_enrollments(request):
    enrollments = Enrollment.objects.all()

    return render(request, 'manage_enrollments.html', {
        'enrollments': enrollments
    })