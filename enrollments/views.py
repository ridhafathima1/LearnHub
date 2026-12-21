from django.shortcuts import redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from accounts.views import student_required
from courses.models import Course
from .models import Enrollment
@login_required
@student_required
def enroll_course(request,course_id):
    course=get_object_or_404(Course,id=course_id)
    enrollment,created=Enrollment.objects.get_or_create(
        student=request.user,
        course=course
    )
    return redirect('student_dashboard')
