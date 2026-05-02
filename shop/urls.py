from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.home, name='home'),
    path('catalog/', views.product_list, name='catalog'),
    path('product/<int:pk>/', views.product_detail, name='detail'),

    
    path('category/add/', views.create_category, name='create_category'),
    path('product/add/', views.create_product, name='create_product'),
    path('product/<int:pk>/review/', views.add_review, name='add_review'),

    # Аутентификация
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]