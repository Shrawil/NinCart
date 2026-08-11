from django.urls import path
from . import views

urlpatterns = [
    path('', views.inventory, name="inventory"),
    path('create_item/', views.create_item, name="create_item"),
]