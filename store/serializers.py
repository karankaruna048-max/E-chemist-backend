from rest_framework import serializers
from .models import Product, Category, Brand


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'image', 'description','slug', 'icon', 'spl_category','notes']


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ['id', 'name', 'image_preview', 'description', 'notes', 'slug']


class ProductSerializer(serializers.ModelSerializer):
    original_price = serializers.DecimalField(max_digits=10, decimal_places=2, required=False)
    hazard_level = serializers.CharField(required=False, allow_blank=True)
    
    # Use slug fields for category and brand
    category = serializers.SlugRelatedField(
        queryset=Category.objects.all(),
        slug_field='slug'
    )
    brand = serializers.SlugRelatedField(
        queryset=Brand.objects.all(),
        slug_field='slug'
    )

    class Meta:
        model = Product
        fields = '__all__'
