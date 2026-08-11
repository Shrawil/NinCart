from django.urls import path
from . import views

urlpatterns = [
    path('', views.inventory, name="inventory"),
    path('create_item/', views.create_item, name="create_item"),
    path('delete_item/<int:item_id>/', views.delete_item, name="delete_item"),
]