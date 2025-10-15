from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.urls import reverse
# from django.contrib.auth.forms import UserCreationForm
# We removed the above import because we created our form in forms.py extending user creation form
from .forms import CustomUserCreationForm

# Create your views here.

def dashboard(request):
    return render(request, "users/dashboard.html")


def sign_up(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)    # This line logs in the user. If not written the user will stay logged out after signing up.
            return redirect(reverse("dashboard"))
    else:
        form = CustomUserCreationForm()  # for GET requests

    return render(request, "registration/sign_up.html", {"form": form})


