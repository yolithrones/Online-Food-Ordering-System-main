from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Order, OrderItem, Review
from restaurants.models import Dish, Restaurant


@login_required
# Shopping cart - using session storage (simple approach, could upgrade to database later)
def cart(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    
    # build cart items list from session data
    for dish_id, quantity in cart.items():
        try:
            dish = Dish.objects.get(id=int(dish_id), is_available=True)
            subtotal = dish.price * quantity
            cart_items.append({
                'dish': dish,
                'quantity': quantity,
                'subtotal': subtotal,
            })
            total += subtotal
        except Dish.DoesNotExist:
            # dish might have been deleted or made unavailable
            continue
    
    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'orders/cart.html', context)


@login_required
def add_to_cart(request, dish_id):
    """Add dish to cart"""
    dish = get_object_or_404(Dish, id=dish_id, is_available=True)
    cart = request.session.get('cart', {})
    
    dish_id_str = str(dish_id)
    if dish_id_str in cart:
        cart[dish_id_str] += 1
    else:
        cart[dish_id_str] = 1
    
    request.session['cart'] = cart
    messages.success(request, f'{dish.name} added to cart!')
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'cart_count': sum(cart.values())})
    
    return redirect('orders:cart')


@login_required
def remove_from_cart(request, item_id):
    """Remove item from cart"""
    cart = request.session.get('cart', {})
    dish_id_str = str(item_id)
    
    if dish_id_str in cart:
        dish = get_object_or_404(Dish, id=item_id)
        del cart[dish_id_str]
        request.session['cart'] = cart
        messages.success(request, f'{dish.name} removed from cart!')
    
    return redirect('orders:cart')


@login_required
def checkout(request):
    """Checkout and create order"""
    cart = request.session.get('cart', {})
    if not cart:
        messages.error(request, 'Your cart is empty!')
        return redirect('orders:cart')
    
    # Calculate total and get restaurant
    total = 0
    restaurant_id = None
    for dish_id, quantity in cart.items():
        dish = get_object_or_404(Dish, id=int(dish_id))
        if not restaurant_id:
            restaurant_id = dish.restaurant.id
        total += dish.price * quantity
    
    if request.method == 'POST':
        restaurant_id = request.POST.get('restaurant_id')
        delivery_address = request.POST.get('delivery_address')
        phone_number = request.POST.get('phone_number')
        special_instructions = request.POST.get('special_instructions', '')
        
        if not restaurant_id or not delivery_address or not phone_number:
            messages.error(request, 'Please fill in all required fields!')
            return redirect('orders:checkout')
        
        restaurant = get_object_or_404(Restaurant, id=restaurant_id)
        
        # Create order
        order = Order.objects.create(
            customer=request.user,
            restaurant=restaurant,
            delivery_address=delivery_address,
            phone_number=phone_number,
            special_instructions=special_instructions,
        )
        
        # Create order items
        total = 0
        for dish_id, quantity in cart.items():
            dish = get_object_or_404(Dish, id=int(dish_id))
            OrderItem.objects.create(
                order=order,
                dish=dish,
                quantity=quantity,
                price=dish.price,
            )
            total += dish.price * quantity
        
        order.total_amount = total
        order.save()
        
        # Clear cart
        request.session['cart'] = {}
        
        messages.success(request, f'Order #{order.id} placed successfully!')
        return redirect('orders:order_detail', order_id=order.id)
    
    context = {
        'total': total,
        'restaurant_id': restaurant_id,
    }
    return render(request, 'orders/checkout.html', context)


@login_required
def my_orders(request):
    """User's order history"""
    orders = Order.objects.filter(customer=request.user).order_by('-created_at')
    
    context = {
        'orders': orders,
    }
    return render(request, 'orders/my_orders.html', context)


@login_required
def order_detail(request, order_id):
    """Order detail page"""
    order = get_object_or_404(Order, id=order_id, customer=request.user)
    
    context = {
        'order': order,
    }
    return render(request, 'orders/order_detail.html', context)


@login_required
def add_review(request, restaurant_id):
    """Add or update review for a restaurant"""
    if not request.user.is_customer():
        messages.error(request, 'Only customers can leave reviews.')
        return redirect('restaurants:home')
    
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    
    # Check if user has ordered from this restaurant
    has_ordered = Order.objects.filter(customer=request.user, restaurant=restaurant).exists()
    if not has_ordered:
        messages.error(request, 'You must place an order from this restaurant before leaving a review.')
        return redirect('restaurants:restaurant_detail', restaurant_id=restaurant_id)
    
    # Get or create review
    review, created = Review.objects.get_or_create(
        customer=request.user,
        restaurant=restaurant,
        defaults={'rating': 5, 'comment': ''}
    )
    
    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment', '')
        
        if rating:
            try:
                rating = int(rating)
                if 1 <= rating <= 5:
                    review.rating = rating
                    review.comment = comment
                    review.save()
                    
                    # Update restaurant rating
                    reviews = restaurant.reviews.all()
                    if reviews.exists():
                        total_rating = sum(r.rating for r in reviews)
                        restaurant.rating = total_rating / reviews.count()
                        restaurant.total_reviews = reviews.count()
                        restaurant.save()
                    
                    messages.success(request, 'Review submitted successfully!')
                    return redirect('restaurants:restaurant_detail', restaurant_id=restaurant_id)
                else:
                    messages.error(request, 'Rating must be between 1 and 5.')
            except ValueError:
                messages.error(request, 'Invalid rating value.')
    
    context = {
        'restaurant': restaurant,
        'review': review,
    }
    return render(request, 'orders/add_review.html', context)