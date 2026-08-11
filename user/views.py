from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.hashers import make_password, check_password
from .models import User

def home(request):
    if request.session["user_id"]:
        user = User.objects.get(id=request.session["user_id"])
    return render(
        request,
        "home.html",
        {"user":user}
    )

def cart(request):
    return render(
        request,
        "cart.html"
    )

def logout_view(request):
    request.session.flush()
    return redirect("home")

def login_view(request):
    error = None
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = User.objects.filter(username=username).first()
        if user is None:
            error = "Invalid Credentials."
        elif not check_password(password, user.password):
            error = "Incorrect password."
        else:
            request.session["user_id"] = user.id #We can use session to get role in other views much more eficient.
            return redirect("home")
    return render(
        request,
        "login.html",
        { "error":error }
    )

def register_view(request):
    error = None
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        repeat_password = request.POST.get("password2")
        if password == repeat_password:
            user = User.objects.filter(username=username).first()
            if user:
                error = "User with that username already exists."
            else:
                user = User.objects.create(
                    username=username,
                    password=make_password(password)
                )
                user.save()
                request.session["user_id"] = user.id
                return redirect("home")
        else: error = "Password did not match."
        return render(
            request,
            "register.html",
            {"error":error}
        )
    return render(
        request,
        "register.html"
    )