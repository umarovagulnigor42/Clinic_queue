from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from main.forms import CustomUserCreationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required

import main.models as models
# Create your views here.
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = authenticate(request=request,
                username=form.cleaned_data.get("username"),
                password=form.cleaned_data.get("password")
            )
            if user is not None:
                login(request, user)
                print(user, user.role)
                if user.role == 'admin' or user.is_superuser:
                    return redirect('/admin_page/')
                elif user.role == 'doctor':
                    return redirect('/doctor/')
                else:
                    return redirect('/home/')
        else:
            return redirect("/")
    form = AuthenticationForm()
    return render(request, "auth_form.html", {"form": form})

def register_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(data=request.POST)
        if form.is_valid():
            user = form.save()
            user.role = 'client'     
            user.save()
            login(request, user)
            return redirect("/home/")
        else:
          return redirect("/register")
    form = CustomUserCreationForm()
    
    return render(request, "auth_form.html", {"form": form})

def logout_view(request):
    logout(request)
    return redirect("/")
