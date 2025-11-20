from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from .models import Restaurant, Dish, Category, FoodType, RestaurantVideo
from orders.models import Order

# Home page - shows all active restaurants
def home(request):
    restaurants = Restaurant.objects.filter(is_active=True)
    categories = Category.objects.all()  # for filtering
    food_types = FoodType.objects.all()  # for filtering
    
    context = {
        'restaurants': restaurants,
        'categories': categories,
        'food_types': food_types,
    }
    return render(request, 'restaurants/home.html', context)


# Search functionality - can search by name, filter by category/food type
def search(request):
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    food_type_id = request.GET.get('food_type', '')
    
    # start with all active restaurants and available dishes
    restaurants = Restaurant.objects.filter(is_active=True)
    dishes = Dish.objects.filter(is_available=True)
    
    # if there's a search query, filter by name or description
    if query:
        restaurants = restaurants.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
        dishes = dishes.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
    
    # apply filters if selected
    if category_id:
        dishes = dishes.filter(category_id=category_id)
    
    if food_type_id:
        dishes = dishes.filter(food_type_id=food_type_id)
    
    context = {
        'restaurants': restaurants,
        'dishes': dishes,
        'query': query,
        'categories': Category.objects.all(),  # for the filter dropdowns
        'food_types': FoodType.objects.all(),
    }
    return render(request, 'restaurants/search.html', context)


def restaurant_detail(request, restaurant_id):
    """Restaurant detail page"""
    restaurant = get_object_or_404(Restaurant, id=restaurant_id, is_active=True)
    dishes = restaurant.dishes.filter(is_available=True)
    categories = Category.objects.filter(dishes__restaurant=restaurant).distinct()
    
    # Get reviews
    from orders.models import Review, Order
    reviews = Review.objects.filter(restaurant=restaurant).order_by('-created_at')[:10]
    
    # Check if user has reviewed this restaurant
    user_review = None
    has_ordered = False
    if request.user.is_authenticated and request.user.is_customer():
        try:
            user_review = Review.objects.get(customer=request.user, restaurant=restaurant)
        except Review.DoesNotExist:
            pass
        
        # Check if user has ordered from this restaurant
        has_ordered = Order.objects.filter(customer=request.user, restaurant=restaurant).exists()
    
    context = {
        'restaurant': restaurant,
        'dishes': dishes,
        'categories': categories,
        'reviews': reviews,
        'user_review': user_review,
        'has_ordered': has_ordered,
    }
    return render(request, 'restaurants/restaurant_detail.html', context)


def dish_detail(request, dish_id):
    """Dish detail page"""
    dish = get_object_or_404(Dish, id=dish_id, is_available=True)
    
    context = {
        'dish': dish,
    }
    return render(request, 'restaurants/dish_detail.html', context)


# ==================== RESTAURANT OWNER VIEWS ====================

@login_required
def owner_dashboard(request):
    """Restaurant owner dashboard"""
    if not request.user.is_restaurant_owner():
        messages.error(request, 'Access denied. Restaurant owners only.')
        return redirect('restaurants:home')
    
    # Check if restaurant exists
    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        messages.info(request, 'Please register your restaurant first.')
        return redirect('restaurants:register_restaurant')
    
    # Get statistics
    total_dishes = restaurant.dishes.count()
    available_dishes = restaurant.dishes.filter(is_available=True).count()
    total_orders = restaurant.orders.count()
    pending_orders = restaurant.orders.filter(status='pending').count()
    recent_orders = restaurant.orders.order_by('-created_at')[:5]
    
    context = {
        'restaurant': restaurant,
        'total_dishes': total_dishes,
        'available_dishes': available_dishes,
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'recent_orders': recent_orders,
    }
    return render(request, 'restaurants/owner/dashboard.html', context)


@login_required
def register_restaurant(request):
    """Restaurant registration form"""
    if not request.user.is_restaurant_owner():
        messages.error(request, 'Access denied. Restaurant owners only.')
        return redirect('restaurants:home')
    
    # Check if restaurant already exists
    if hasattr(request.user, 'restaurant'):
        messages.info(request, 'You already have a restaurant registered.')
        return redirect('restaurants:owner_dashboard')
    
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        address = request.POST.get('address')
        phone = request.POST.get('phone')
        email = request.POST.get('email', '')
        logo = request.FILES.get('logo')
        
        if not all([name, description, address, phone]):
            messages.error(request, 'Please fill in all required fields!')
        else:
            restaurant = Restaurant.objects.create(
                owner=request.user,
                name=name,
                description=description,
                address=address,
                phone=phone,
                email=email,
                logo=logo,
            )
            messages.success(request, 'Restaurant registered successfully!')
            return redirect('restaurants:owner_dashboard')
    
    return render(request, 'restaurants/owner/register_restaurant.html')


@login_required
def edit_restaurant(request):
    """Edit restaurant details"""
    if not request.user.is_restaurant_owner():
        messages.error(request, 'Access denied. Restaurant owners only.')
        return redirect('restaurants:home')
    
    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        messages.info(request, 'Please register your restaurant first.')
        return redirect('restaurants:register_restaurant')
    
    if request.method == 'POST':
        restaurant.name = request.POST.get('name', restaurant.name)
        restaurant.description = request.POST.get('description', restaurant.description)
        restaurant.address = request.POST.get('address', restaurant.address)
        restaurant.phone = request.POST.get('phone', restaurant.phone)
        restaurant.email = request.POST.get('email', restaurant.email)
        
        if 'logo' in request.FILES:
            restaurant.logo = request.FILES['logo']
        
        restaurant.save()
        messages.success(request, 'Restaurant details updated successfully!')
        return redirect('restaurants:owner_dashboard')
    
    context = {
        'restaurant': restaurant,
    }
    return render(request, 'restaurants/owner/edit_restaurant.html', context)


@login_required
def manage_dishes(request):
    """List all dishes for restaurant owner"""
    if not request.user.is_restaurant_owner():
        messages.error(request, 'Access denied. Restaurant owners only.')
        return redirect('restaurants:home')
    
    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        messages.info(request, 'Please register your restaurant first.')
        return redirect('restaurants:register_restaurant')
    
    dishes = restaurant.dishes.all().order_by('-created_at')
    
    context = {
        'restaurant': restaurant,
        'dishes': dishes,
    }
    return render(request, 'restaurants/owner/manage_dishes.html', context)


@login_required
def add_dish(request):
    """Add new dish"""
    if not request.user.is_restaurant_owner():
        messages.error(request, 'Access denied. Restaurant owners only.')
        return redirect('restaurants:home')
    
    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        messages.info(request, 'Please register your restaurant first.')
        return redirect('restaurants:register_restaurant')
    
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        category_id = request.POST.get('category')
        food_type_id = request.POST.get('food_type')
        price = request.POST.get('price')
        image = request.FILES.get('image')
        is_available = request.POST.get('is_available') == 'on'
        
        if not all([name, description, price]):
            messages.error(request, 'Please fill in all required fields!')
        else:
            try:
                category = Category.objects.get(id=category_id) if category_id else None
                food_type = FoodType.objects.get(id=food_type_id) if food_type_id else None
                
                Dish.objects.create(
                    restaurant=restaurant,
                    name=name,
                    description=description,
                    category=category,
                    food_type=food_type,
                    price=price,
                    image=image,
                    is_available=is_available,
                )
                messages.success(request, 'Dish added successfully!')
                return redirect('restaurants:manage_dishes')
            except (Category.DoesNotExist, FoodType.DoesNotExist, ValueError) as e:
                messages.error(request, 'Invalid category or food type selected.')
    
    categories = Category.objects.all()
    food_types = FoodType.objects.all()
    
    context = {
        'restaurant': restaurant,
        'categories': categories,
        'food_types': food_types,
    }
    return render(request, 'restaurants/owner/add_dish.html', context)


@login_required
def edit_dish(request, dish_id):
    """Edit existing dish"""
    if not request.user.is_restaurant_owner():
        messages.error(request, 'Access denied. Restaurant owners only.')
        return redirect('restaurants:home')
    
    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        messages.info(request, 'Please register your restaurant first.')
        return redirect('restaurants:register_restaurant')
    
    dish = get_object_or_404(Dish, id=dish_id, restaurant=restaurant)
    
    if request.method == 'POST':
        dish.name = request.POST.get('name', dish.name)
        dish.description = request.POST.get('description', dish.description)
        category_id = request.POST.get('category')
        food_type_id = request.POST.get('food_type')
        dish.price = request.POST.get('price', dish.price)
        dish.is_available = request.POST.get('is_available') == 'on'
        
        if category_id:
            try:
                dish.category = Category.objects.get(id=category_id)
            except Category.DoesNotExist:
                pass
        else:
            dish.category = None
        
        if food_type_id:
            try:
                dish.food_type = FoodType.objects.get(id=food_type_id)
            except FoodType.DoesNotExist:
                pass
        else:
            dish.food_type = None
        
        if 'image' in request.FILES:
            dish.image = request.FILES['image']
        
        dish.save()
        messages.success(request, 'Dish updated successfully!')
        return redirect('restaurants:manage_dishes')
    
    categories = Category.objects.all()
    food_types = FoodType.objects.all()
    
    context = {
        'restaurant': restaurant,
        'dish': dish,
        'categories': categories,
        'food_types': food_types,
    }
    return render(request, 'restaurants/owner/edit_dish.html', context)


@login_required
def delete_dish(request, dish_id):
    """Delete dish"""
    if not request.user.is_restaurant_owner():
        messages.error(request, 'Access denied. Restaurant owners only.')
        return redirect('restaurants:home')
    
    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        messages.info(request, 'Please register your restaurant first.')
        return redirect('restaurants:register_restaurant')
    
    dish = get_object_or_404(Dish, id=dish_id, restaurant=restaurant)
    
    if request.method == 'POST':
        dish_name = dish.name
        dish.delete()
        messages.success(request, f'{dish_name} deleted successfully!')
        return redirect('restaurants:manage_dishes')
    
    context = {
        'dish': dish,
    }
    return render(request, 'restaurants/owner/delete_dish.html', context)


@login_required
def restaurant_orders(request):
    """View and manage restaurant orders with status filter"""
    if not request.user.is_restaurant_owner():
        messages.error(request, 'Access denied. Restaurant owners only.')
        return redirect('restaurants:home')
    
    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        messages.info(request, 'Please register your restaurant first.')
        return redirect('restaurants:register_restaurant')
    
    status_filter = request.GET.get('status', '')
    orders = restaurant.orders.all()
    
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    orders = orders.order_by('-created_at')
    
    context = {
        'restaurant': restaurant,
        'orders': orders,
        'status_filter': status_filter,
    }
    return render(request, 'restaurants/owner/restaurant_orders.html', context)


@login_required
def update_order_status(request, order_id):
    """Update order status"""
    if not request.user.is_restaurant_owner():
        messages.error(request, 'Access denied. Restaurant owners only.')
        return redirect('restaurants:home')
    
    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        messages.info(request, 'Please register your restaurant first.')
        return redirect('restaurants:register_restaurant')
    
    order = get_object_or_404(Order, id=order_id, restaurant=restaurant)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Order.STATUS_CHOICES):
            order.status = new_status
            if new_status == 'delivered':
                from django.utils import timezone
                order.delivered_at = timezone.now()
            order.save()
            messages.success(request, f'Order #{order.id} status updated to {order.get_status_display()}')
        else:
            messages.error(request, 'Invalid status selected.')
    
    return redirect('restaurants:restaurant_orders')


@login_required
def upload_menu_card(request):
    """Upload menu card"""
    if not request.user.is_restaurant_owner():
        messages.error(request, 'Access denied. Restaurant owners only.')
        return redirect('restaurants:home')
    
    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        messages.info(request, 'Please register your restaurant first.')
        return redirect('restaurants:register_restaurant')
    
    if request.method == 'POST':
        if 'menu_card' in request.FILES:
            restaurant.menu_card = request.FILES['menu_card']
            restaurant.save()
            messages.success(request, 'Menu card uploaded successfully!')
            return redirect('restaurants:owner_dashboard')
        else:
            messages.error(request, 'Please select a file to upload.')
    
    context = {
        'restaurant': restaurant,
    }
    return render(request, 'restaurants/owner/upload_menu_card.html', context)


@login_required
def manage_videos(request):
    """List and manage restaurant videos"""
    if not request.user.is_restaurant_owner():
        messages.error(request, 'Access denied. Restaurant owners only.')
        return redirect('restaurants:home')
    
    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        messages.info(request, 'Please register your restaurant first.')
        return redirect('restaurants:register_restaurant')
    
    videos = restaurant.videos.all().order_by('-created_at')
    
    context = {
        'restaurant': restaurant,
        'videos': videos,
    }
    return render(request, 'restaurants/owner/manage_videos.html', context)


@login_required
def add_video(request):
    """Add new video"""
    if not request.user.is_restaurant_owner():
        messages.error(request, 'Access denied. Restaurant owners only.')
        return redirect('restaurants:home')
    
    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        messages.info(request, 'Please register your restaurant first.')
        return redirect('restaurants:register_restaurant')
    
    if request.method == 'POST':
        title = request.POST.get('title')
        video_url = request.POST.get('video_url')
        description = request.POST.get('description', '')
        
        if not all([title, video_url]):
            messages.error(request, 'Please fill in all required fields!')
        else:
            RestaurantVideo.objects.create(
                restaurant=restaurant,
                title=title,
                video_url=video_url,
                description=description,
            )
            messages.success(request, 'Video added successfully!')
            return redirect('restaurants:manage_videos')
    
    context = {
        'restaurant': restaurant,
    }
    return render(request, 'restaurants/owner/add_video.html', context)


@login_required
def edit_video(request, video_id):
    """Edit existing video"""
    if not request.user.is_restaurant_owner():
        messages.error(request, 'Access denied. Restaurant owners only.')
        return redirect('restaurants:home')
    
    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        messages.info(request, 'Please register your restaurant first.')
        return redirect('restaurants:register_restaurant')
    
    video = get_object_or_404(RestaurantVideo, id=video_id, restaurant=restaurant)
    
    if request.method == 'POST':
        video.title = request.POST.get('title', video.title)
        video.video_url = request.POST.get('video_url', video.video_url)
        video.description = request.POST.get('description', video.description)
        video.save()
        messages.success(request, 'Video updated successfully!')
        return redirect('restaurants:manage_videos')
    
    context = {
        'restaurant': restaurant,
        'video': video,
    }
    return render(request, 'restaurants/owner/edit_video.html', context)


@login_required
def delete_video(request, video_id):
    """Delete video"""
    if not request.user.is_restaurant_owner():
        messages.error(request, 'Access denied. Restaurant owners only.')
        return redirect('restaurants:home')
    
    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        messages.info(request, 'Please register your restaurant first.')
        return redirect('restaurants:register_restaurant')
    
    video = get_object_or_404(RestaurantVideo, id=video_id, restaurant=restaurant)
    
    if request.method == 'POST':
        video_title = video.title
        video.delete()
        messages.success(request, f'{video_title} deleted successfully!')
        return redirect('restaurants:manage_videos')
    
    context = {
        'video': video,
    }
    return render(request, 'restaurants/owner/delete_video.html', context)
