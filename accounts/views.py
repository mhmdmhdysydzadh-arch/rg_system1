# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import CustomLoginForm

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')  # اگر کاربر لاگین هست، به صفحه اصلی

    form = CustomLoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect('home')

    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

def logout_view(request):
    if request.user.is_authenticated:
        return redirect('home')  # اگر کاربر لاگین هست، به صفحه اصلی

    form = CustomLoginForm(request, data=request.POST or None)
    if request.method == 'GET' and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect('home')

    return render(request, 'accounts/logut.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('logout')