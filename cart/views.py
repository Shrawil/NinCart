from django.shortcuts import render, redirect
from .models import Cart, CartItem
from user.models import User
from inventory.models import Items
from django.contrib import messages

def check_session(request):
    try:
        user = User.objects.get(id=request.session['user_id'])
        return True
    except KeyError:
        return False


def cart(request):
    if not check_session(request):
        return redirect("login")
    
    user = User.objects.get(id=request.session['user_id'])

    # Create or get the cart
    cart, created = Cart.objects.get_or_create(user=user)

    # Get cart items
    cart_items = CartItem.objects.filter(cart=cart)
    
    return render(request, "cart.html", {"items":cart_items})

def add_to_cart(request, item_id):
    if not check_session(request):
        return redirect("login")
    # Get the actual item using the item_id
    item = Items.objects.get(id=item_id)

    # Get the user who's cart will add the item
    if request.session['user_id']:
        user = User.objects.get(id=request.session['user_id'])
    else: 
        return redirect("login")

    # Get the cart by user
    cart, _ = Cart.objects.get_or_create(user=user)

    # Create or get an item from user's cart
    cart_item, created = CartItem.objects.get_or_create(cart=cart, item=item)

    if not created:
        cart_item.quantity += 1
        cart_item.save()
    messages.success(request, "Item added to cart!")
    return redirect("home")

def remove_from_cart(request, item_id):
    if not check_session(request):
        return redirect("login")
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    user = User.objects.get(id=user_id)

    item = Items.objects.get(id=item_id)
    print(item.name)

    cart = Cart.objects.get(user=user)

    cart_item = CartItem.objects.get(
        cart=cart,
        item=item
    )

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()
    messages.warning(request, "Item removed from cart!")
    return redirect("cart")