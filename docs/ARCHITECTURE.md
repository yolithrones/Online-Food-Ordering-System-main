# RestaurantHub Architecture Documentation

## Project Overview

RestaurantHub is a Django-based online food ordering system designed to connect customers with restaurants. The system supports three main user types: customers, restaurant owners, and administrators.

## System Architecture

### Technology Stack
- **Backend Framework:** Django 4.2.7
- **Database:** SQLite (development), can be migrated to PostgreSQL/MySQL for production
- **Frontend:** Bootstrap 5.3, HTML5, CSS3
- **Image Processing:** Pillow
- **Python Version:** 3.13+

### Project Structure

```
RestaurantHub/
├── accounts/              # User authentication and management
│   ├── models.py          # Custom User model with roles
│   ├── views.py           # Registration, login, profile
│   ├── forms.py           # User registration and login forms
│   └── urls.py            # Account-related URLs
│
├── restaurants/           # Restaurant and menu management
│   ├── models.py          # Restaurant, Dish, Category, FoodType models
│   ├── views.py           # Restaurant browsing, search, details
│   └── urls.py            # Restaurant-related URLs
│
├── orders/                # Order processing
│   ├── models.py          # Order, OrderItem, Review models
│   ├── views.py           # Cart, checkout, order history
│   └── urls.py            # Order-related URLs
│
├── admin_panel/           # Administrative functions
│   ├── views.py           # Dashboard, category/food type management
│   └── urls.py            # Admin panel URLs
│
├── RestaurantHub/         # Main project configuration
│   ├── settings.py        # Django settings
│   ├── urls.py            # Root URL configuration
│   └── wsgi.py            # WSGI configuration
│
├── templates/             # Base templates
├── static/                # Static files (CSS, JS)
└── media/                 # User-uploaded files (images)
```

## Database Schema

### Core Models

#### User (Custom)
- Extends Django's AbstractUser
- Fields: username, email, role, phone_number, address
- Roles: customer, restaurant_owner, admin

#### Restaurant
- One-to-one relationship with User (owner)
- Fields: name, description, address, phone, email, logo, menu_card, rating
- Status: is_active flag for soft deletion

#### Dish
- Many-to-one with Restaurant
- Fields: name, description, price, image, category, food_type
- Status: is_available flag

#### Category
- Admin-managed food categories
- Used for organizing dishes

#### FoodType
- Admin-managed food types (Veg, Non-Veg, Vegan)
- Restaurant owners select from existing types

#### Order
- Many-to-one with User (customer) and Restaurant
- Fields: status, total_amount, delivery_address, phone_number
- Status workflow: pending → confirmed → preparing → ready → delivered

#### OrderItem
- Many-to-one with Order and Dish
- Stores quantity and price at time of order

## Authentication & Authorization

### User Roles

1. **Customer**
   - Can browse restaurants and dishes
   - Add items to cart
   - Place orders
   - View order history
   - Change password

2. **Restaurant Owner**
   - All customer permissions
   - Create restaurant profile
   - Add/edit dishes
   - Upload menu cards and videos
   - View restaurant orders
   - Change password

3. **Admin**
   - Full system access
   - Manage categories and food types
   - View all orders and reports
   - Access admin dashboard

### Session Management
- Cart stored in Django sessions
- User sessions managed by Django's authentication middleware

## URL Routing

### Main Routes
- `/` - Home page (restaurant listing)
- `/search/` - Search restaurants and dishes
- `/restaurant/<id>/` - Restaurant detail page
- `/accounts/register/` - User registration
- `/accounts/login/` - User login
- `/orders/cart/` - Shopping cart
- `/orders/checkout/` - Checkout process
- `/admin-panel/` - Admin dashboard

## Business Logic

### Order Flow
1. Customer browses restaurants/dishes
2. Adds items to session-based cart
3. Proceeds to checkout
4. Enters delivery information
5. Order created with status "pending"
6. Restaurant owner can update order status
7. Customer can track order status

### Search & Filtering
- Full-text search on restaurant/dish names and descriptions
- Filter by category
- Filter by food type
- Results show both restaurants and individual dishes

## Security Considerations

### Current Implementation
- CSRF protection enabled
- Password validation
- User authentication required for orders
- Role-based access control

### Production Recommendations
- Change SECRET_KEY
- Set DEBUG = False
- Configure ALLOWED_HOSTS
- Use HTTPS
- Implement rate limiting
- Add input sanitization
- Use environment variables for sensitive data

## Performance Considerations

### Current Approach
- Simple queries (can be optimized)
- Session-based cart (lightweight)
- No caching implemented

### Optimization Opportunities
- Add database indexes on frequently queried fields
- Implement caching for restaurant listings
- Use select_related/prefetch_related for related objects
- Consider pagination for large result sets
- Move cart to database for better persistence

## Future Enhancements

1. **Payment Integration**
   - Payment gateway integration
   - Multiple payment methods

2. **Real-time Features**
   - WebSocket for order updates
   - Real-time order tracking

3. **Communication**
   - Email notifications
   - SMS alerts
   - In-app messaging

4. **Advanced Features**
   - Restaurant ratings and reviews
   - Delivery tracking
   - Order scheduling
   - Loyalty programs
   - Promotional codes

## Development Notes

- Virtual environment: `RestaurantHub_venv/`
- Database migrations: Run `python manage.py migrate`
- Static files: Collected to `static/` directory
- Media files: Stored in `media/` directory
- Admin interface: Available at `/admin/`

## Deployment Checklist

- [ ] Set DEBUG = False
- [ ] Configure ALLOWED_HOSTS
- [ ] Generate new SECRET_KEY
- [ ] Set up production database (PostgreSQL recommended)
- [ ] Configure static file serving
- [ ] Set up media file storage (S3 or similar)
- [ ] Configure email backend
- [ ] Set up SSL/HTTPS
- [ ] Configure logging
- [ ] Set up monitoring
- [ ] Backup strategy

