from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.models import Group
def student_required(view_func):
     return user_passes_test(
          lambda user:user.groups.filter(name='student').exists()
     )(view_func)
def instructor_required(view_func):
     return user_passes_test(
          lambda user:user.groups.filter(name='instructor').exists()
     )(view_func)
def admin_required(view_func):
     return user_passes_test(
          lambda user:user.groups.filter(name='admin').exists()
     )(view_func)
def register(request):
    if request.method=='POST':
        form=UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            student_group=Group.objects.get(name='student')
            user.groups.add(student_group)
            return redirect('login')
    else:
            form=UserCreationForm()
    return render(request,'register.html',{
            'form':form
        })
def user_login(request):
    error=None

    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(
            request,
            username=username,
            password=password
        )
        if user is not None:
            login(request,user)
            return redirect('dashboard')
        else:
             error="invalid username or password"
    return render(request,'login.html',{
         'error':error
    })
def user_logout(request):
    logout(request)
    return redirect('login')

