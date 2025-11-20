from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from restaurants.models import Category, FoodType, Restaurant, Dish
from orders.models import Order
from accounts.models import User

# check if user is admin - used for permission decorators
def is_admin(user):
    return user.is_authenticated and user.is_admin()


@login_required
@user_passes_test(is_admin)
# Admin dashboard - shows overview stats and recent activity
def dashboard(request):
    total_restaurants = Restaurant.objects.count()
    total_customers = User.objects.filter(role='customer').count()
    total_orders = Order.objects.count()
    total_categories = Category.objects.count()
    total_food_types = FoodType.objects.count()
    
    # get the 10 most recent orders
    recent_orders = Order.objects.order_by('-created_at')[:10]
    
    context = {
        'total_restaurants': total_restaurants,
        'total_customers': total_customers,
        'total_orders': total_orders,
        'total_categories': total_categories,
        'total_food_types': total_food_types,
        'recent_orders': recent_orders,
    }
    return render(request, 'admin_panel/dashboard.html', context)


@login_required
@user_passes_test(is_admin)
def categories(request):
    """Manage categories"""
    categories_list = Category.objects.all()
    return render(request, 'admin_panel/categories.html', {'categories': categories_list})


@login_required
@user_passes_test(is_admin)
def add_category(request):
    """Add new category"""
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description', '')
        if name:
            Category.objects.create(name=name, description=description)
            messages.success(request, 'Category added successfully!')
            return redirect('admin_panel:categories')
        else:
            messages.error(request, 'Category name is required!')
    return render(request, 'admin_panel/add_category.html')


@login_required
@user_passes_test(is_admin)
def delete_category(request, category_id):
    """Delete category"""
    category = get_object_or_404(Category, id=category_id)
    category.delete()
    messages.success(request, 'Category deleted successfully!')
    return redirect('admin_panel:categories')


@login_required
@user_passes_test(is_admin)
def food_types(request):
    """Manage food types"""
    food_types_list = FoodType.objects.all()
    return render(request, 'admin_panel/food_types.html', {'food_types': food_types_list})


@login_required
@user_passes_test(is_admin)
def add_food_type(request):
    """Add new food type"""
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description', '')
        if name:
            FoodType.objects.create(name=name, description=description)
            messages.success(request, 'Food type added successfully!')
            return redirect('admin_panel:food_types')
        else:
            messages.error(request, 'Food type name is required!')
    return render(request, 'admin_panel/add_food_type.html')


@login_required
@user_passes_test(is_admin)
def delete_food_type(request, food_type_id):
    """Delete food type"""
    food_type = get_object_or_404(FoodType, id=food_type_id)
    food_type.delete()
    messages.success(request, 'Food type deleted successfully!')
    return redirect('admin_panel:food_types')


@login_required
@user_passes_test(is_admin)
def reports(request):
    """Generate reports"""
    restaurants = Restaurant.objects.all()
    customers = User.objects.filter(role='customer')
    orders = Order.objects.all()
    
    context = {
        'restaurants': restaurants,
        'customers': customers,
        'orders': orders,
    }
    return render(request, 'admin_panel/reports.html', context)


@login_required
@user_passes_test(is_admin)
def restaurant_orders(request):
    """View all restaurant orders"""
    status_filter = request.GET.get('status', '')
    orders = Order.objects.all()
    
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    context = {
        'orders': orders.order_by('-created_at'),
        'status_filter': status_filter,
    }
    return render(request, 'admin_panel/restaurant_orders.html', context)
