from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator
from decimal import Decimal

User = get_user_model()

# Categories like Appetizers, Main Course, etc.
# Admin can add/edit these
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)  # optional description
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Categories"  # fixes plural in admin
        ordering = ['name']  # alphabetical order
    
    def __str__(self):
        return self.name


# Food types - Veg, Non-Veg, Vegan, etc.
# Only admin can create these, restaurant owners just select from existing ones
class FoodType(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


# Restaurant model - one restaurant per owner (one-to-one relationship)
class Restaurant(models.Model):
    owner = models.OneToOneField(User, on_delete=models.CASCADE, related_name='restaurant')
    name = models.CharField(max_length=200)
    description = models.TextField()  # about the restaurant
    address = models.TextField()
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True)  # optional
    logo = models.ImageField(upload_to='restaurants/logos/', blank=True, null=True)
    menu_card = models.ImageField(upload_to='restaurants/menu_cards/', blank=True, null=True)  # PDF or image
    is_active = models.BooleanField(default=True)  # can deactivate restaurants
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.00, 
                                 validators=[MinValueValidator(Decimal('0.00'))])
    total_reviews = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-rating', 'name']  # highest rated first, then alphabetical
    
    def __str__(self):
        return self.name


class Dish(models.Model):
    """Dish/Menu items"""
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='dishes')
    name = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='dishes')
    food_type = models.ForeignKey(FoodType, on_delete=models.SET_NULL, null=True, related_name='dishes')
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    image = models.ImageField(upload_to='dishes/', blank=True, null=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Dishes"
        ordering = ['category', 'name']
    
    def __str__(self):
        return f"{self.name} - {self.restaurant.name}"


class RestaurantVideo(models.Model):
    """Videos uploaded by restaurant owners"""
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='videos')
    title = models.CharField(max_length=200)
    video_url = models.URLField(help_text="YouTube or video URL")
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.restaurant.name}"
