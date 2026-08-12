from django.shortcuts import render, redirect, get_object_or_404
from .models import Items, Category

def inventory(request):
    return redirect("create_item")

def create_item(request):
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
    Items.objects.filter(id=item_id).delete()
    return redirect("home")