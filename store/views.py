from re import search
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Category, Product, Brand
from .serializers import BrandSerializer, CategorySerializer, ProductSerializer


# ----------------- Product Views -----------------
@api_view(['GET', 'POST'])
def product_list(request):
    if request.method == 'GET':
        products = Product.objects.all()

        def get_query_list(param):
            val = request.query_params.get(param)
            return [v.strip() for v in val.split(',')] if val else []

        brands = get_query_list('brand')            # ?brand=chempure OR ?brand=chempure,labtech
        categories = get_query_list('category')      # ?category=acids OR ?category=acids,safety-gear
        hazard_levels = get_query_list('hazard_level')  # ?hazard_level=low,high
        in_stock = request.query_params.get('in_stock')  # true/false
        featured = request.query_params.get('featured')  # true/false
        search = get_query_list('search') 
        sortBy = get_query_list('sortBy')  # ?sortBy=name,price

        if brands:
            products = products.filter(brand__slug__in=brands)
        if categories:
            products = products.filter(category__slug__in=categories)
        if hazard_levels:
            products = products.filter(hazard_level__in=hazard_levels)
        if in_stock is not None:
            products = products.filter(in_stock=in_stock.lower() == 'true')
        if featured is not None:
            products = products.filter(featured_product=featured.lower() == 'true')
        if search:
            print(f"Search terms: {search}")
            products = products.filter(name__icontains=search[0])
        if sortBy:
            print(f"Sort options: {sortBy}")    
            if 'ASC' in sortBy:
                print(f"Sorting by: {sortBy}")
                products = products.order_by('name')
            if 'DESC' in sortBy:
                products = products.order_by('-name')
            if 'low-high' in sortBy:
                products = products.order_by('price')
            if 'high-low' in sortBy:
                products = products.order_by('-price')
            if 'discount' in sortBy:
                products = products.filter(discount__isnull=False).order_by('-discount')


        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)


@api_view(['GET', 'PUT', 'DELETE', 'PATCH'])
def product_detail(request, slug):
    try:
        product = Product.objects.get(slug=slug)
    except Product.DoesNotExist:
        return Response({'error': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = ProductSerializer(product)
        return Response(serializer.data)
    
    elif request.method == 'PATCH':
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'PUT':
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ----------------- Category Views -----------------
@api_view(['GET', 'POST'])
def category_list(request):
    if request.method == 'GET':
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        if isinstance(request.data, list):
            serializer = CategorySerializer(data=request.data, many=True)
        else:
            serializer = CategorySerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE', 'PATCH'])
def category_detail(request, slug):
    try:
        category = Category.objects.get(slug=slug)
    except Category.DoesNotExist:
        return Response({'error': 'Category not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = CategorySerializer(category)
        return Response(serializer.data)

    elif request.method == 'PATCH':
        serializer = CategorySerializer(category, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'PUT':
        serializer = CategorySerializer(category, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ----------------- Brand Views -----------------
@api_view(['GET', 'POST'])
def brand_list(request):
    if request.method == 'GET':
        brands = Brand.objects.all()
        serializer = BrandSerializer(brands, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        if isinstance(request.data, list):
            serializer = BrandSerializer(data=request.data, many=True)
        else:
            serializer = BrandSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE', 'PATCH'])
def brand_detail(request, slug):
    try:
        brand = Brand.objects.get(slug=slug)
    except Brand.DoesNotExist:
        return Response({'error': 'Brand not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = BrandSerializer(brand)
        return Response(serializer.data)

    elif request.method == 'PATCH':
        serializer = BrandSerializer(brand, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    elif request.method == 'PUT':
        serializer = BrandSerializer(brand, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        brand.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
