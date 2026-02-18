from django.shortcuts import render
from .models import signup_master
# Create your views here.
def signup(request):
    if request.method=="POST":
        Name=request.POST['name']
        email=request.POST['email']
        password=request.POST['pwd']
        mobile=request.POST['mobile']
        ob=signup_master.objects.create(user_name=Name,email=email,password=password,mobile_no=mobile)
        ob.save()
        return render(request,"signup.html",{'msg':'Register successsfull...'})

    return render(request,"signup.html")