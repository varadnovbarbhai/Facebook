from django.shortcuts import render, redirect
from .forms import RegistrationForm, LoginForm
from django.contrib.auth import login , logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

def register_view(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("register")

    else:
        form = RegistrationForm()

    return render(request, "accounts/register.html", {"form": form})

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")

    else:
        form = LoginForm()

    return render(request, "accounts/login.html", {"form": form})

@login_required
def home_view(request):
    return render(request, "accounts/home.html")

@require_POST
def logout_view(request):
    logout(request)
    return redirect("login")
