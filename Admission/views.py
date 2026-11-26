
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .models import Admission


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def courses(request):
    return render(request, 'courses.html')



@login_required(login_url='login')
def admission(request):

    if request.method == 'POST':

        Admission.objects.create(
            name=request.user.first_name or request.user.username,
            email=request.user.email,
            phone=request.POST.get('phone'),
            dob=request.POST.get('dob') or None,
            gender=request.POST.get('gender'),
            course=request.POST.get('course'),
            address=request.POST.get('address')
        )

        messages.success(request, 'Admission application submitted successfully!')

        return redirect('dashboard')

    return render(request, 'admission.html')



def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        messages.error(request, 'Invalid email or password!')

    return render(request, 'login.html')


def register(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match!')
            return redirect('register')

        if User.objects.filter(username=email).exists():
            messages.error(request, 'Email already registered!')
            return redirect('register')

        User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=full_name
        )

        messages.success(request, 'Registration successful! Please login.')
        return redirect('login')

    return render(request, 'register.html')



@login_required(login_url='login')
def dashboard(request):

    student = request.user

    admission = Admission.objects.filter(
        email=student.email
    ).order_by('-submitted_at').first()

    return render(request, 'dashboard.html', {
        'student': student,
        'admission': admission
    })



def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('dashboard')
