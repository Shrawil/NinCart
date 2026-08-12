from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('register/', views.register_view, name="register"),
    path('login/', views.login_view, name="login"),
    path('logout/', views.logout_view, name="logout"),
    path('search_view/', views.search_view, name="search_view"),
    path('show_items/<int:c_id>/', views.show_items, name="show_items"),
    path('analytics/', views.analytics, name="analytics"),
]