from django.shortcuts import render, redirect
from user.models import User

# Create your views here.
def inventory(request):
    if request.session["user_id"]:
        user = User.objects.get(id=request.session["user_id"])
        if user.role != "admin":
            return redirect("home")
    return render(
        request,
        "inventory.html"
    )