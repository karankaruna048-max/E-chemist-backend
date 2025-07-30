from django.contrib import admin
from .models import Product , Brand, Category

@admin.register(Product)
# admin.site.register(Product,ProductAdmin)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'category', 'price', 'in_stock', 'hazard_level')
    search_fields = ('name', 'brand', 'category')
    list_filter = ('category', 'brand', 'hazard_level', 'in_stock')

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
