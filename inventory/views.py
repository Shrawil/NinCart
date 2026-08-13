from django.shortcuts import render, redirect, get_object_or_404
from .models import Items, Category
from user.models import User

def isAdmin(request):
    try:
        user = User.objects.get(id=request.session['user_id'])
        if user.role == 'admin':
            return True
        return False
    except KeyError:
        return False

def inventory(request):
    if not isAdmin(request):
        return redirect("login")
    return redirect("create_item")

def edit_item(request, item_id):
    if not isAdmin(request):
        return redirect("login")
    item = Items.objects.get(id=item_id)
    categories = Category.objects.all()
    if request.method == "POST":
        try:
            category = get_object_or_404(Category, id=request.POST.get("itemcategory"))
        except:
            category = item.category
        image = request.FILES.get("itemimage")
        if not image:
            image = item.image
        item.name = request.POST.get("itemname")
        item.price = request.POST.get("itemprice")
        item.category = category
        item.company = request.POST.get("itemcompany")
        item.desc = request.POST.get("itemdesc")
        item.image = image
        item.stock = request.POST.get("itemstock")
        item.save()
        return redirect("home")
    return render(
        request,
        "edit_item.html",
        { 
            "item":item,
            "categories":categories,
        }
    )

def create_item(request):
    if not isAdmin(request):
        return redirect("login")
    if request.method == "POST":
        name = request.POST.get("itemname")
        price = request.POST.get("itemprice")
        company = request.POST.get("itemcompany")
        category_id = request.POST.get("itemcategory")
        image = request.FILES.get("itemimage")
        description = request.POST.get("itemdesc")
        stock = request.POST.get("itemstock")

        category_obj = get_object_or_404(Category, id=category_id)
        Items.objects.create(
            name=name, 
            company=company, 
            category=category_obj, 
            price=price, 
            image=image, 
            desc=description, 
            stock=stock
        )
        return redirect("home")
    
    categories = Category.objects.all()
    return render(request, "create_item.html", {"categories": categories})

def delete_item(request, item_id):
    if not isAdmin(request):
        return redirect("login")
    Items.objects.filter(id=item_id).delete()
    return redirect("home")