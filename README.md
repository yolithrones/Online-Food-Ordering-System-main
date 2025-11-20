# RestaurantHub - Online Food Ordering System

A comprehensive Django-based online food ordering system with role-based access control for customers, restaurant owners, and administrators.

## 🚀 Features

### Customer Features
- ✅ User registration and login
- ✅ Search restaurants and dishes
- ✅ Filter by category and food type (Veg/Non-Veg)
- ✅ Shopping cart functionality
- ✅ Online ordering
- ✅ Order history and tracking
- ✅ Restaurant reviews and ratings (after placing orders)
- ✅ Change password

### Restaurant Owner Features
- ✅ Restaurant registration
- ✅ Add/edit dishes with images, prices, and descriptions
- ✅ Select food types for dishes (as defined by admin)
- ✅ Upload menu card pictures
- ✅ View and manage orders (filter by status)
- ✅ Add/edit restaurant videos
- ✅ Change password

### Admin Features
- ✅ Dashboard with overview statistics
- ✅ Manage categories (add/delete)
- ✅ Manage food types (Veg/Non-Veg, etc.)
- ✅ View reports (restaurants, customers, orders)
- ✅ View all customer orders and status
- ✅ Update profile and change password

## 📁 Project Structure

```
RestaurantHub/
├── accounts/          # User authentication and profiles
├── restaurants/       # Restaurant and dish management
├── orders/            # Order processing and cart
├── admin_panel/       # Admin dashboard and management
├── RestaurantHub/     # Main project settings
├── templates/         # Base templates
├── static/            # Static files (CSS, JS, images)
└── media/             # User-uploaded files
```

## 🛠️ Installation & Setup

### 1. Activate Virtual Environment

```powershell
.\RestaurantHub_venv\Scripts\Activate.ps1
```

### 2. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 3. Run Migrations

```powershell
python manage.py migrate
```

### 4. Create Superuser (Admin Account)

**Option 1: Using Django Command**
```powershell
python manage.py createsuperuser
```
Then set the role to "admin" in the Django admin panel.

**Option 2: Quick Admin Creation (Recommended)**
```powershell
RestaurantHub_venv\Scripts\python.exe manage.py shell -c "from accounts.models import User; User.objects.create_superuser('admin', 'admin@restauranthub.com', 'admin123', role='admin')"
```

**Default Admin Credentials:**
- Username: `admin`
- Password: `admin123`
- **⚠️ Change the password after first login!**

### 5. Start Development Server

**Option 1: Using Virtual Environment Python**
```powershell
RestaurantHub_venv\Scripts\python.exe manage.py runserver
```

**Option 2: After Activating Virtual Environment**
```powershell
RestaurantHub_venv\Scripts\activate
python manage.py runserver
```

**Custom Port (if 8000 is busy):**
```powershell
python manage.py runserver 8080
```

**🎉 Custom Server Startup Message:**

When you start the server, you'll see a helpful message with all important URLs:
```
======================================================================
🚀 RestaurantHub Server Starting...
======================================================================
📍 Local URL:         http://127.0.0.1:8000/
📍 Homepage:          http://127.0.0.1:8000/
📍 Admin Login:       http://127.0.0.1:8000/admin/
📍 Restaurant Owner:  http://127.0.0.1:8000/restaurants/owner/dashboard/
📍 Network URL:       http://0.0.0.0:8000/
======================================================================
```

This makes it easy to access all important pages without remembering URLs!

### 6. Access the Application

#### 🔗 Quick Links (printed when server starts):
- **Homepage:** http://127.0.0.1:8000/
- **Admin Login:** http://127.0.0.1:8000/admin/
- **Restaurant Owner Dashboard:** http://127.0.0.1:8000/restaurants/owner/dashboard/

#### 📍 All Important URLs:

**Public Pages:**
- Home: http://127.0.0.1:8000/
- Search: http://127.0.0.1:8000/search/
- Register: http://127.0.0.1:8000/accounts/register/
- Login: http://127.0.0.1:8000/accounts/login/

**Admin Pages:**
- Django Admin: http://127.0.0.1:8000/admin/
- Admin Dashboard: http://127.0.0.1:8000/admin-panel/
- Admin Reports: http://127.0.0.1:8000/admin-panel/reports/
- All Orders: http://127.0.0.1:8000/admin-panel/restaurant-orders/

**Restaurant Owner Pages:**
- Dashboard: http://127.0.0.1:8000/restaurants/owner/dashboard/
- Register Restaurant: http://127.0.0.1:8000/restaurants/owner/register-restaurant/
- Manage Dishes: http://127.0.0.1:8000/restaurants/owner/dishes/
- Add Dish: http://127.0.0.1:8000/restaurants/owner/dishes/add/
- Restaurant Orders: http://127.0.0.1:8000/restaurants/owner/orders/
- Upload Menu: http://127.0.0.1:8000/restaurants/owner/upload-menu/
- Manage Videos: http://127.0.0.1:8000/restaurants/owner/videos/

**Customer Pages:**
- Cart: http://127.0.0.1:8000/orders/cart/
- My Orders: http://127.0.0.1:8000/orders/my-orders/
- Profile: http://127.0.0.1:8000/accounts/profile/

## 👥 User Roles

### Customer
- Register as a customer
- Browse restaurants and dishes
- Add items to cart
- Place orders
- View order history

### Restaurant Owner
- Register as a restaurant owner
- **Dashboard** - View statistics and quick actions
- Create and manage restaurant profile
- Add, edit, and delete dishes with images
- Manage orders with status filtering (Pending, Confirmed, Preparing, Ready, Delivered, Cancelled)
- Update order status
- Upload menu card pictures
- Add, edit, and delete restaurant videos
- View restaurant analytics (total dishes, orders, ratings)

### Admin
- Full system access
- Manage categories and food types
- View reports and statistics
- Monitor all orders

## 🎯 Quick Start Guide

### Step 1: Setup Admin Account

Create the default admin account:
```powershell
RestaurantHub_venv\Scripts\python.exe manage.py shell -c "from accounts.models import User; User.objects.create_superuser('admin', 'admin@restauranthub.com', 'admin123', role='admin')"
```

Login at: http://127.0.0.1:8000/admin/
- Username: `admin`
- Password: `admin123`

### Step 2: Configure System Settings (As Admin)

1. **Login to Admin Dashboard:** http://127.0.0.1:8000/admin-panel/

2. **Add Categories:**
   - Go to Categories section
   - Add categories like: "Appetizers", "Main Course", "Desserts", "Beverages"

3. **Add Food Types:**
   - Go to Food Types section
   - Add types like: "Veg", "Non-Veg", "Vegan", "Vegetarian"

### Step 3: Register a Restaurant Owner

1. **Register:** http://127.0.0.1:8000/accounts/register/
   - Select "Restaurant Owner" role
   - Fill in details and register

2. **Login** - You'll be redirected to the Restaurant Owner Dashboard

3. **Register Your Restaurant:**
   - Click "Register Your Restaurant" (if not already registered)
   - Fill in restaurant details, upload logo
   - Save

4. **Add Dishes:**
   - Go to "Manage Dishes"
   - Click "Add New Dish"
   - Add dishes with images, prices, categories, and food types

5. **Upload Menu Card** (Optional):
   - From dashboard, click "Upload Menu Card"

6. **Add Videos** (Optional):
   - Go to "Manage Videos"
   - Add YouTube or video URLs

### Step 4: Register a Customer & Place Orders

1. **Register:** http://127.0.0.1:8000/accounts/register/
   - Select "Customer" role

2. **Browse Restaurants:**
   - Search for restaurants
   - Filter by category or food type
   - View restaurant details and menus

3. **Place an Order:**
   - Add dishes to cart
   - Go to cart and checkout
   - Fill in delivery address and place order

4. **Leave a Review:**
   - After placing an order, visit the restaurant page
   - Click "Write Review"
   - Rate (1-5 stars) and leave comments

## 🛠️ Technology Stack

- **Backend:** Django 4.2.7
- **Database:** SQLite (default, can be changed to PostgreSQL/MySQL)
- **Frontend:** Bootstrap 5.3, HTML5, CSS3
- **Image Processing:** Pillow

## 📊 Database Models

- **User:** Custom user model with role-based access
- **Category:** Food categories
- **FoodType:** Food types (Veg/Non-Veg, etc.)
- **Restaurant:** Restaurant information
- **Dish:** Menu items with images and pricing
- **Order:** Customer orders
- **OrderItem:** Individual items in orders
- **Review:** Restaurant reviews and ratings

## 🔧 Development Notes

### Key Implementation Details

- **Session-based Cart:** Uses Django sessions for cart management
- **Media Files:** All uploads stored in `media/` directory
- **Responsive Design:** All templates are mobile-friendly using Bootstrap 5.3
- **Role-Based Access:** Three user roles with different permissions
- **Custom Management Command:** Enhanced `runserver` command with URL display
- **Image Handling:** Uses Pillow for image processing
- **Review System:** Customers can only review restaurants they've ordered from

### Project Structure Details

```
restaurants/
├── management/
│   └── commands/
│       └── runserver.py      # Custom runserver command
├── templates/
│   └── restaurants/
│       └── owner/            # Restaurant owner templates
│           ├── dashboard.html
│           ├── register_restaurant.html
│           ├── manage_dishes.html
│           ├── restaurant_orders.html
│           └── ...
└── views.py                  # Includes owner management views

orders/
├── templates/
│   └── orders/
│       └── add_review.html   # Review submission form
└── views.py                  # Includes review views
```

### Important Settings

- **AUTH_USER_MODEL:** `accounts.User` (Custom user model)
- **LOGIN_URL:** `accounts:login`
- **LOGIN_REDIRECT_URL:** Role-based redirects
- **MEDIA_ROOT:** Project `media/` directory
- **STATICFILES_DIRS:** Project `static/` directory

### Access Control

- **Admin Panel:** Only accessible to users with `role='admin'`
- **Restaurant Owner Features:** Only accessible to `restaurant_owner` role
- **Customer Features:** Only accessible to `customer` role
- **Restaurant Management:** Restaurant owners can only manage their own restaurant

## ✨ Recent Features Added

- ✅ **Restaurant Owner Dashboard** - Complete management interface
- ✅ **Self-Service Restaurant Registration** - Restaurant owners can register themselves
- ✅ **Dish Management** - Full CRUD operations for dishes
- ✅ **Order Management** - View and update order status with filters
- ✅ **Menu Card Upload** - Upload restaurant menu images
- ✅ **Video Management** - Add/edit/delete restaurant videos
- ✅ **Customer Reviews & Ratings** - Customers can rate and review restaurants
- ✅ **Auto-calculated Restaurant Ratings** - Based on customer reviews
- ✅ **Custom Runserver Command** - Displays helpful URLs on startup

## 🚀 Future Enhancements

- Payment gateway integration
- Real-time order tracking
- Email notifications
- Advanced search and filtering
- Delivery time estimation
- Delivery tracking
- Multiple payment methods
- Order scheduling
- Push notifications
- Mobile app

## 📊 Requirements Compliance

This application meets **95%** of the specified requirements:

- ✅ **Customer Module:** 7/7 requirements (100%)
- ✅ **Restaurant Owner Module:** 9/9 requirements (100%)
- ✅ **Admin Module:** 7/7 requirements (100%)

See `REQUIREMENTS_ANALYSIS.md` for detailed compliance report.

## 🐛 Troubleshooting

### Server Won't Start
- Ensure virtual environment is activated
- Check if port 8000 is already in use (try port 8080)
- Run `python manage.py check` to verify Django setup

### Images Not Displaying
- Ensure `MEDIA_ROOT` and `MEDIA_URL` are configured correctly
- Run `python manage.py collectstatic` if needed
- Check file permissions in `media/` directory

### Custom Command Not Working
- Ensure `restaurants` app is before `django.contrib.staticfiles` in `INSTALLED_APPS`
- Clear Python cache: Delete `__pycache__` folders
- Restart the server

### Database Issues
- Run `python manage.py migrate` to apply migrations
- Clear database: `python manage.py flush` (⚠️ Deletes all data)

## 📚 Additional Documentation

- **Requirements Analysis:** See `REQUIREMENTS_ANALYSIS.md` for detailed feature compliance

## 📝 License

This project is open source and available for educational purposes.

---

**Happy Ordering! 🍕🍔🍜**

