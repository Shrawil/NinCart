from django.urls import path
from . import views

urlpatterns = [
    path('', views.cart, name="cart"),
    path('add_to_cart/<int:item_id>/', views.add_to_cart, name="add_to_cart"),
    path('remove_from_cart/<int:item_id>/', views.remove_from_cart, name="remove_from_cart"),
    path('my_orders/', views.my_orders, name="my_orders"),
    path('order_item/<int:item_id>/', views.order_item, name="order_item"),
]