from django.contrib.auth.models import AbstractUser
from django.db import models

# Custom user model to handle different user types
# We need this because customers, restaurant owners, and admins have different permissions
class User(AbstractUser):
    # User roles - decided to keep it simple with these three types
    ROLE_CHOICES = [
        ('customer', 'Customer'),
        ('restaurant_owner', 'Restaurant Owner'),
        ('admin', 'Admin'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='customer')
    phone_number = models.CharField(max_length=15, blank=True)  # optional for now
    address = models.TextField(blank=True)  # delivery address for customers
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        # makes it easier to see in admin panel
        return f"{self.username} ({self.get_role_display()})"
    
    # helper methods to check user type - cleaner than checking role string everywhere
    def is_customer(self):
        return self.role == 'customer'
    
    def is_restaurant_owner(self):
        return self.role == 'restaurant_owner'
    
    def is_admin(self):
        return self.role == 'admin'
