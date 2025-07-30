from django.urls import path
from . import views

urlpatterns = [
    # Product URLs
    path('products/', views.product_list, name='product_list'),
    path('products/<int:pk>/', views.product_detail, name='product_detail'),

    # Category URLs
    path('categories/', views.category_list, name='category_list'),
    path('categories/<int:pk>/', views.category_detail, name='category_detail'),

    # Brand URLs
    path('brands/', views.brand_list, name='brand_list'),
    path('brands/<int:pk>/', views.brand_detail, name='brand_detail'),
]
