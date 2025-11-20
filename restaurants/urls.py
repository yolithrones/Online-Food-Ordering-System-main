from django.urls import path
from . import views

app_name = 'restaurants'

urlpatterns = [
    # Public views
    path('', views.home, name='home'),
    path('search/', views.search, name='search'),
    path('restaurant/<int:restaurant_id>/', views.restaurant_detail, name='restaurant_detail'),
    path('dish/<int:dish_id>/', views.dish_detail, name='dish_detail'),
    
    # Restaurant Owner views
    path('owner/dashboard/', views.owner_dashboard, name='owner_dashboard'),
    path('owner/register-restaurant/', views.register_restaurant, name='register_restaurant'),
    path('owner/edit-restaurant/', views.edit_restaurant, name='edit_restaurant'),
    path('owner/dishes/', views.manage_dishes, name='manage_dishes'),
    path('owner/dishes/add/', views.add_dish, name='add_dish'),
    path('owner/dishes/<int:dish_id>/edit/', views.edit_dish, name='edit_dish'),
    path('owner/dishes/<int:dish_id>/delete/', views.delete_dish, name='delete_dish'),
    path('owner/orders/', views.restaurant_orders, name='restaurant_orders'),
    path('owner/orders/<int:order_id>/update-status/', views.update_order_status, name='update_order_status'),
    path('owner/upload-menu/', views.upload_menu_card, name='upload_menu_card'),
    path('owner/videos/', views.manage_videos, name='manage_videos'),
    path('owner/videos/add/', views.add_video, name='add_video'),
    path('owner/videos/<int:video_id>/edit/', views.edit_video, name='edit_video'),
    path('owner/videos/<int:video_id>/delete/', views.delete_video, name='delete_video'),
]

