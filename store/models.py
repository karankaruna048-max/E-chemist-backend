from django.db import models
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=100, default='Uncategorized')
    slug = models.SlugField(max_length=120, blank=True)
    image = models.URLField(null=True, blank=True)
    description = models.TextField(default='No description provided')
    icon = models.CharField(max_length=25, null=True, blank=True, default='droplet')
    spl_category = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True,null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    notes = models.TextField(null=True, blank=True, default='No notes provided')

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Brand(models.Model):
    name = models.CharField(max_length=100, default='Unknown Brand')
    slug = models.SlugField(max_length=120, blank=True)
    image_preview = models.URLField(null=True, blank=True)
    description = models.TextField(default='No description provided')
    created_at = models.DateTimeField(auto_now_add=True,null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    notes = models.TextField(null=True, blank=True, default='No notes provided')

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Product(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=120, blank=True)
    description = models.TextField(default='No description provided')
    price = models.DecimalField(max_digits=8, decimal_places=2)
    original_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    discount = models.PositiveIntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    image = models.URLField()
    in_stock = models.BooleanField(default=True)
    featured_product = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True,null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    notes = models.TextField(null=True, blank=True, default='No notes provided')

    HAZARD_LEVELS = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]
    hazard_level = models.CharField(max_length=10, choices=HAZARD_LEVELS, null=True, blank=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            # Ensure uniqueness
            counter = 1
            new_slug = base_slug
            while Product.objects.filter(slug=new_slug).exists():
                counter += 1
                new_slug = f"{base_slug}-{counter}"
            self.slug = new_slug
        super().save(*args, **kwargs)
