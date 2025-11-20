from django.contrib import admin
from .models import Category, FoodType, Restaurant, Dish, RestaurantVideo


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name']


@admin.register(FoodType)
class FoodTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name']


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'rating', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'owner__username']
    readonly_fields = ['rating', 'total_reviews']


@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ['name', 'restaurant', 'category', 'food_type', 'price', 'is_available']
    list_filter = ['is_available', 'category', 'food_type', 'restaurant']
    search_fields = ['name', 'description']


@admin.register(RestaurantVideo)
class RestaurantVideoAdmin(admin.ModelAdmin):
    list_display = ['title', 'restaurant', 'created_at']
    list_filter = ['created_at', 'restaurant']
    search_fields = ['title', 'restaurant__name']
