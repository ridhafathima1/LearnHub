from accounts.views import admin_required,instructor_required,student_required
from enrollments.models import Enrollment
from django.shortcuts import redirect,render
from django.contrib.auth.decorators import login_required
@login_required
def dashboard_redirect(request):
    user=request.user
    if user.groups.filter(name='admin').exists():
        return redirect('admin_dashboard')
    elif user.groups.filter(name='instructor').exists():
        return redirect('instructor_dashboard')
    elif user.groups.filter(name='student').exists():
        return redirect('student_dashboard')
    else:
        return redirect('login')
@admin_required
def admin_dashboard(request):
    return render(request,'admin_dashboard.html')
@instructor_required
def instructor_dashboard(request):
    return render(request,'instructor_dashboard.html')
@student_required
def student_dashboard(request):
    enrollments=Enrollment.objects.filter(student=request.user)

    return render(request,'student_dashboard.html',{
        'enrollments':enrollments
    })
