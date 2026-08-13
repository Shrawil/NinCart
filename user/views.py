from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.hashers import make_password, check_password
from .models import User
from inventory.models import Items, Category
from django.db.models import Count

def home(request):
    category = Category.objects.all()
    items = Items.objects.all()
    return render(
        request,
        "home.html",
        {
            "category":category,
            "items":items,
        }
    )

def analytics(request):

    items = Items.objects.all()

    categories = list(
        Items.objects.values(
            "category__name"
        ).annotate(
            total=Count("id")
        )
    )

    top_products = Items.objects.order_by('-order_count')[:10]

    item_names = [p.name for p in top_products]
    order_counts = [p.order_count for p in top_products]

    return render(
        request,
        "analytics.html",
        {
            "categories": categories,
            "items": items,
            "item_names": item_names,
            "order_counts": order_counts,
        }
    )

def show_items(request, c_name):
    category = Category.objects.all()
    c_id = Category.objects.get(name=c_name).id
    items = Items.objects.filter(category=c_id)
    return render(
        request,
        "show_items.html",
        {
            "items":items,
            "cat":category,
            "category":Category.objects.filter(id=c_id).first(),
        }
    )

def search_view(request):
    if request.method == "POST":
        query = request.POST.get("q", "")
        # Return an empty queryset when no search term is entered.
        items = Items.objects.none()
        if query:
            items = Items.objects.filter(
                name__icontains=query
            )
    return render(request, "home.html", {
        "query": query,
        "items": items,
    })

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