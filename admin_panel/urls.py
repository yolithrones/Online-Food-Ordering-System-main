from django.urls import path
from . import views

app_name = 'admin_panel'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('categories/', views.categories, name='categories'),
    path('categories/add/', views.add_category, name='add_category'),
    path('categories/delete/<int:category_id>/', views.delete_category, name='delete_category'),
    path('food-types/', views.food_types, name='food_types'),
    path('food-types/add/', views.add_food_type, name='add_food_type'),
    path('food-types/delete/<int:food_type_id>/', views.delete_food_type, name='delete_food_type'),
    path('reports/', views.reports, name='reports'),
    path('restaurant-orders/', views.restaurant_orders, name='restaurant_orders'),
]

