from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import user_passes_test
def student_required(view_func):
     return user_passes_test(
          lambda user:user.groud.filter(name='Student').exists()
     )(view_func)
def instructor_required(view_func):
     return user_passes_test(
          lambda user:user.groups.filter(name='Instructor').exists()
     )(view_func)
def admin_required(view_func):
     return user_passes_test(
          lambda user:user.groups.filter(name='Admin').exists()
     )(view_func)
def register(request):
    if request.method=='POST':
        form=UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
            form=UserCreationForm()
    return render(request,'register.html',{
            'form':form
        })
def user_login(request):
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
            return redirect('course_list')
    return render(request,'login.html')
def user_logout(request):
    logout(request)
    return redirect('login')

