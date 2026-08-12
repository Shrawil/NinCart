from .models import User

def custom_user(request):
    user_id = request.session.get("user_id")
    if user_id:
        user = User.objects.filter(id=user_id).first()
    else:
        user = None
    return {"user": user}