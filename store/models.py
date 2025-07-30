from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    preview = models.URLField(null=True, blank=True)  # Image link for category

    def __str__(self):
        return self.name


class Brand(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    original_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    discount = models.PositiveIntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    image = models.URLField()
    in_stock = models.BooleanField(default=True)
    featured_product = models.BooleanField(default=False)  # New boolean field

    HAZARD_LEVELS = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]
    hazard_level = models.CharField(max_length=10, choices=HAZARD_LEVELS, null=True, blank=True)

    def __str__(self):
        return self.name
