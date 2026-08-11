from django.shortcuts import render, redirect
from user.models import User
from .models import Items

def inventory(request):
    if request.session["user_id"]:
        user = User.objects.get(id=request.session["user_id"])
        if user.role != "admin":
            return redirect("home")
    items = Items.objects.all()
    return render(
        request,
        "inventory.html",
        {"items":items}
    )

def create_item(request):
    if request.method == "POST":
        name = request.POST.get("itemname")
        company = request.POST.get("itemcompany")
        image = request.FILES.get("itemimage")
        description = request.POST.get("itemdesc")
        stock = request.POST.get("itemstock")
        item = Items.objects.create(name=name, company=company, image=image, desc=description, stock=stock)
        item.save()
        return redirect("inventory")
    return render(
        request,
        "create_item.html"
    )

def delete_item(request, item_id):
    Items.objects.filter(id=item_id).delete()
    return redirect("inventory")