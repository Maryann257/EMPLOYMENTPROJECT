from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Registration
from .forms import EmployeeRegistrationForm

# Create your views here.

def home(request):
    return render(request,'index.html')

def register(request):
    if request.method == 'POST':
        form = EmployeeRegistrationForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            Registration.objects.create(
                fname=data["fname"],
                lname=data["lname"],
                password=data["password"],
                confirmpassword=data["confirm_password"],
                email=data["email"],
                mobile=data["mobile"],
                country=data.get("country", ""),
            )
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = EmployeeRegistrationForm()

    return render(request, 'register.html', {"form": form})

def employers(request):
    return render(request,'employers.html')

def businesses(request):
    return render(request,'businesses.html')
    