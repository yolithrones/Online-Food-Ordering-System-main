# RestaurantHub API Documentation

## Overview

This document describes the URL patterns and view functions available in the RestaurantHub application. All views are function-based and use Django's standard request/response pattern.

## Authentication Views

### Registration
- **URL:** `/accounts/register/`
- **Method:** GET, POST
- **View:** `accounts.views.register`
- **Description:** User registration form. Supports customer and restaurant owner registration.
- **Template:** `accounts/register.html`

### Login
- **URL:** `/accounts/login/`
- **Method:** GET, POST
- **View:** `accounts.views.login_view`
- **Description:** User authentication. Redirects based on user role after login.
- **Template:** `accounts/login.html`

### Logout
- **URL:** `/accounts/logout/`
- **Method:** GET
- **View:** `accounts.views.logout_view`
- **Description:** Logs out the current user and redirects to home.

### Profile
- **URL:** `/accounts/profile/`
- **Method:** GET
- **View:** `accounts.views.profile`
- **Authentication:** Required
- **Template:** `accounts/profile.html`

### Change Password
- **URL:** `/accounts/change-password/`
- **Method:** GET, POST
- **View:** `accounts.views.change_password`
- **Authentication:** Required
- **Template:** `accounts/change_password.html`

## Restaurant Views

### Home
- **URL:** `/`
- **Method:** GET
- **View:** `restaurants.views.home`
- **Description:** Displays all active restaurants with categories and food types for filtering.
- **Template:** `restaurants/home.html`
- **Context:**
  - `restaurants`: QuerySet of active restaurants
  - `categories`: All categories
  - `food_types`: All food types

### Search
- **URL:** `/search/`
- **Method:** GET
- **View:** `restaurants.views.search`
- **Description:** Search restaurants and dishes with optional category and food type filters.
- **Template:** `restaurants/search.html`
- **Query Parameters:**
  - `q`: Search query string
  - `category`: Category ID filter
  - `food_type`: Food type ID filter
- **Context:**
  - `restaurants`: Filtered restaurants
  - `dishes`: Filtered dishes
  - `query`: Search query
  - `categories`: All categories
  - `food_types`: All food types

### Restaurant Detail
- **URL:** `/restaurant/<restaurant_id>/`
- **Method:** GET
- **View:** `restaurants.views.restaurant_detail`
- **Description:** Shows restaurant details and menu organized by category.
- **Template:** `restaurants/restaurant_detail.html`
- **Context:**
  - `restaurant`: Restaurant object
  - `dishes`: Available dishes
  - `categories`: Categories with dishes

### Dish Detail
- **URL:** `/dish/<dish_id>/`
- **Method:** GET
- **View:** `restaurants.views.dish_detail`
- **Description:** Shows individual dish details.
- **Template:** `restaurants/dish_detail.html`
- **Context:**
  - `dish`: Dish object

## Order Views

### Cart
- **URL:** `/orders/cart/`
- **Method:** GET
- **View:** `orders.views.cart`
- **Authentication:** Required
- **Description:** Displays shopping cart with items and total.
- **Template:** `orders/cart.html`
- **Context:**
  - `cart_items`: List of cart items with dish, quantity, subtotal
  - `total`: Total cart value

### Add to Cart
- **URL:** `/orders/add-to-cart/<dish_id>/`
- **Method:** GET
- **View:** `orders.views.add_to_cart`
- **Authentication:** Required
- **Description:** Adds dish to session cart. Supports AJAX requests.
- **Response:** Redirects to cart or JSON for AJAX

### Remove from Cart
- **URL:** `/orders/remove-from-cart/<item_id>/`
- **Method:** GET
- **View:** `orders.views.remove_from_cart`
- **Authentication:** Required
- **Description:** Removes item from cart.

### Checkout
- **URL:** `/orders/checkout/`
- **Method:** GET, POST
- **View:** `orders.views.checkout`
- **Authentication:** Required
- **Description:** Checkout form and order creation.
- **Template:** `orders/checkout.html`
- **POST Parameters:**
  - `restaurant_id`: Restaurant ID
  - `delivery_address`: Delivery address
  - `phone_number`: Contact phone
  - `special_instructions`: Optional instructions

### My Orders
- **URL:** `/orders/my-orders/`
- **Method:** GET
- **View:** `orders.views.my_orders`
- **Authentication:** Required
- **Description:** User's order history.
- **Template:** `orders/my_orders.html`
- **Context:**
  - `orders`: User's orders ordered by creation date

### Order Detail
- **URL:** `/orders/order/<order_id>/`
- **Method:** GET
- **View:** `orders.views.order_detail`
- **Authentication:** Required
- **Description:** Detailed view of a specific order.
- **Template:** `orders/order_detail.html`
- **Context:**
  - `order`: Order object with items

## Admin Panel Views

### Dashboard
- **URL:** `/admin-panel/`
- **Method:** GET
- **View:** `admin_panel.views.dashboard`
- **Authentication:** Required (Admin only)
- **Description:** Admin dashboard with statistics and recent orders.
- **Template:** `admin_panel/dashboard.html`
- **Context:**
  - Statistics: total_restaurants, total_customers, total_orders, etc.
  - `recent_orders`: Latest 10 orders

### Categories Management
- **URL:** `/admin-panel/categories/`
- **Method:** GET
- **View:** `admin_panel.views.categories`
- **Authentication:** Required (Admin only)
- **Description:** List all categories.
- **Template:** `admin_panel/categories.html`

### Add Category
- **URL:** `/admin-panel/categories/add/`
- **Method:** GET, POST
- **View:** `admin_panel.views.add_category`
- **Authentication:** Required (Admin only)
- **Description:** Create new category.
- **Template:** `admin_panel/add_category.html`

### Delete Category
- **URL:** `/admin-panel/categories/delete/<category_id>/`
- **Method:** GET
- **View:** `admin_panel.views.delete_category`
- **Authentication:** Required (Admin only)
- **Description:** Delete a category.

### Food Types Management
- **URL:** `/admin-panel/food-types/`
- **Method:** GET
- **View:** `admin_panel.views.food_types`
- **Authentication:** Required (Admin only)
- **Description:** List all food types.
- **Template:** `admin_panel/food_types.html`

### Add Food Type
- **URL:** `/admin-panel/food-types/add/`
- **Method:** GET, POST
- **View:** `admin_panel.views.add_food_type`
- **Authentication:** Required (Admin only)
- **Description:** Create new food type.
- **Template:** `admin_panel/add_food_type.html`

### Delete Food Type
- **URL:** `/admin-panel/food-types/delete/<food_type_id>/`
- **Method:** GET
- **View:** `admin_panel.views.delete_food_type`
- **Authentication:** Required (Admin only)
- **Description:** Delete a food type.

### Reports
- **URL:** `/admin-panel/reports/`
- **Method:** GET
- **View:** `admin_panel.views.reports`
- **Authentication:** Required (Admin only)
- **Description:** View system reports (restaurants, customers, orders).
- **Template:** `admin_panel/reports.html`

### Restaurant Orders
- **URL:** `/admin-panel/restaurant-orders/`
- **Method:** GET
- **View:** `admin_panel.views.restaurant_orders`
- **Authentication:** Required (Admin only)
- **Description:** View all orders with optional status filter.
- **Template:** `admin_panel/restaurant_orders.html`
- **Query Parameters:**
  - `status`: Filter by order status

## Error Handling

All views use Django's standard error handling:
- 404 errors: `get_object_or_404()` for missing objects
- Form validation: Django form validation
- Authentication: `@login_required` decorator
- Permission checks: `@user_passes_test` for admin views

## Response Formats

- HTML: Standard Django template rendering
- JSON: Used for AJAX cart operations
- Redirects: Used after form submissions and actions

## Session Data

The cart is stored in Django sessions:
- Key: `cart`
- Format: `{dish_id: quantity, ...}`
- Type: Dictionary with string keys (dish IDs) and integer values (quantities)

