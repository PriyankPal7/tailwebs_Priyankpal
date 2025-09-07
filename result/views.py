from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.contrib.auth.models import User,auth
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.template import loader
from .models import Student

# Create your views here.
def signup(request):
    if request.method=='POST':
        fn=request.POST['fn']
        ln=request.POST['ln']
        Email=request.POST['email']
        pw1=request.POST['pw1']
        pw2=request.POST['pw2']
        un=request.POST['un']

        # if pw1==pw2:
        #     if User.objects.filter(email=Email).exists():
        #         messages.info(request,"This Email ID already Used")
        #         return redirect("signup")
        #     elif User.objects.filter(username=un).exists():
        #         messages.info(request,"This Username is already Used")
        #         return redirect("signup")
        #     else:
        #         user=User.objects.create_user(username=un,password=pw1,email=Email,first_name=fn,last_name=ln)
        #         user.save()
        #         return redirect("signin")
        # else:
        #     messages.info(request,"Didn't match both password")
        #     return redirect("signup")
        if pw1 != pw2:
            messages.error(request, "Passwords do not match")
            return redirect('signup')

        if User.objects.filter(username=un).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        user = User.objects.create_user(username=un, password=pw1,email=Email,first_name=fn,last_name=ln)
        messages.success(request, "User created successfully")
        return redirect('login')
    
    return render(request, 'signup.html')

        
def login_view(request):
    if request.method=='POST':
        un=request.POST['un']
        pw=request.POST['pw']
        user=authenticate(request,username=un,password=pw)
        if user is not None:
            login(request,user)
            return redirect('home')
        else:
            messages.info(request,"Incorrect Credentials Try Again")
            return redirect("login")
    return render(request,"signin.html")

def logout_view(request):
    logout(request)
    return redirect("login")

@login_required
def students(request):
    mystudents=Student.objects.all().values()
    template=loader.get_template("details.html")
    context={'mystudents':mystudents,}
    return HttpResponse(template.render(context,request))

@login_required
def update(request,id):
    mystudent=Student.objects.get(id=id)
    template=loader.get_template("update.html")
    context={'mystudent':mystudent,}
    return HttpResponse(template.render(context,request))

@login_required
def updaterecord(request,id):
    name=request.POST['name']
    sub=request.POST['sub']
    num=request.POST['num']
    student=Student.objects.get(id=id)
    student.sname=name
    student.subject=sub
    student.mark=num
    student.save()
    return redirect('home')

@login_required
def delete(request,id):
    student=Student.objects.get(id=id)
    student.delete()
    return redirect('home')

@login_required
def add(request):
    template=loader.get_template('add.html')
    return HttpResponse(template.render({},request))

@login_required
def addrecord(request):
    sname=request.POST['sname']
    sub=request.POST['subject']
    mark=request.POST['mark']
    student=Student(sname=sname,subject=sub,mark=mark)
    student.save()
    return redirect('home')