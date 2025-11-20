# RestaurantHub User Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [Customer Guide](#customer-guide)
3. [Restaurant Owner Guide](#restaurant-owner-guide)
4. [Admin Guide](#admin-guide)
5. [FAQs](#faqs)

## Getting Started

### Creating an Account

1. Navigate to the registration page by clicking "Register" in the top navigation
2. Fill in your information:
   - Username (required, unique)
   - Email (required)
   - First and Last Name (optional)
   - Phone Number (optional)
   - **Account Type**: Select either "Customer" or "Restaurant Owner"
   - Password (must meet security requirements)
3. Click "Register"
4. You'll be redirected to the login page
5. Login with your new credentials

### Logging In

1. Click "Login" in the navigation bar
2. Enter your username and password
3. Click "Login"
4. You'll be redirected based on your account type:
   - **Customers**: Home page
   - **Restaurant Owners**: Home page (restaurant dashboard coming soon)
   - **Admins**: Admin dashboard

## Customer Guide

### Browsing Restaurants

1. **Home Page**: View all active restaurants
2. **Search**: Use the search bar to find restaurants or dishes by name
3. **Filter by Category**: Click category buttons (Appetizers, Main Course, etc.)
4. **Filter by Food Type**: Click food type buttons (Veg, Non-Veg, Vegan)

### Viewing Restaurant Details

1. Click on a restaurant card or name
2. View restaurant information:
   - Description
   - Address and contact info
   - Rating
   - Menu card (if available)
3. Browse dishes organized by category

### Adding Items to Cart

1. Navigate to a restaurant's detail page
2. Browse available dishes
3. Click "Add to Cart" on any dish
4. You'll see a confirmation message
5. Items are added to your session cart

### Shopping Cart

1. Click "Cart" in the navigation (cart icon)
2. Review your items:
   - Dish name and restaurant
   - Quantity
   - Price per item
   - Subtotal
3. Remove items by clicking "Remove"
4. View total amount

### Placing an Order

1. Go to your cart
2. Click "Proceed to Checkout"
3. Fill in delivery information:
   - **Delivery Address** (required)
   - **Phone Number** (required)
   - **Special Instructions** (optional)
4. Click "Place Order"
5. You'll receive an order confirmation with order number
6. View order details on the confirmation page

### Viewing Order History

1. Click "My Orders" in the navigation
2. See all your past and current orders
3. View order status:
   - **Pending**: Order received, awaiting confirmation
   - **Confirmed**: Restaurant confirmed the order
   - **Preparing**: Order is being prepared
   - **Ready**: Order is ready for pickup/delivery
   - **Delivered**: Order completed
   - **Cancelled**: Order was cancelled
4. Click "View Details" to see full order information

### Managing Your Profile

1. Click your username in the top right
2. Select "Profile" from dropdown
3. View your account information
4. Click "Change Password" to update your password

## Restaurant Owner Guide

### Creating Your Restaurant

1. Register as a "Restaurant Owner"
2. After registration, you'll need to create your restaurant profile
3. Fill in restaurant details:
   - Restaurant name
   - Description
   - Address
   - Phone number
   - Email (optional)
   - Upload logo (optional)
   - Upload menu card (optional)

### Adding Dishes

1. Navigate to your restaurant management area
2. Click "Add Dish"
3. Fill in dish information:
   - **Name**: Dish name
   - **Description**: Detailed description
   - **Category**: Select from admin-created categories
   - **Food Type**: Select from admin-created food types (Veg, Non-Veg, etc.)
   - **Price**: Set the price
   - **Image**: Upload dish image (optional)
   - **Available**: Toggle availability
4. Click "Save"

### Managing Dishes

- Edit existing dishes
- Toggle availability (mark as unavailable if out of stock)
- Update prices
- Change descriptions

### Viewing Orders

1. Navigate to "Orders" section
2. View all orders for your restaurant
3. Filter by status:
   - Pending
   - Confirmed
   - Preparing
   - Ready
   - Delivered
   - Cancelled
4. Update order status as you progress:
   - Confirm when you receive the order
   - Mark as "Preparing" when you start cooking
   - Mark as "Ready" when order is complete
   - Mark as "Delivered" when delivered

### Uploading Menu Card

1. Go to restaurant settings
2. Upload a menu card image or PDF
3. This will be displayed on your restaurant detail page

### Adding Videos

1. Navigate to "Videos" section
2. Click "Add Video"
3. Enter video URL (YouTube, Vimeo, etc.)
4. Add title and description
5. Save

## Admin Guide

### Accessing Admin Panel

1. Login with an admin account
2. You'll be automatically redirected to the admin dashboard
3. Or navigate to `/admin-panel/` manually

### Dashboard Overview

The dashboard shows:
- Total number of restaurants
- Total number of customers
- Total number of orders
- Total categories and food types
- Recent orders list

### Managing Categories

1. Click "Manage Categories" from dashboard
2. View all existing categories
3. **Add Category**:
   - Click "Add Category"
   - Enter category name
   - Add description (optional)
   - Save
4. **Delete Category**:
   - Click "Delete" next to a category
   - Confirm deletion
   - Note: Categories with dishes cannot be deleted

### Managing Food Types

1. Click "Manage Food Types" from dashboard
2. View all existing food types
3. **Add Food Type**:
   - Click "Add Food Type"
   - Enter name (e.g., "Veg", "Non-Veg", "Vegan")
   - Add description (optional)
   - Save
4. **Delete Food Type**:
   - Click "Delete" next to a food type
   - Confirm deletion
   - Note: Food types used by dishes cannot be deleted

### Viewing Reports

1. Click "View Reports" from dashboard
2. See comprehensive reports:
   - All restaurants list
   - All customers list
   - All orders list
3. Use this data for analysis and decision-making

### Managing Orders

1. Click "View All Orders" from dashboard
2. See all orders across all restaurants
3. Filter by status using the dropdown
4. View order details including:
   - Customer information
   - Restaurant
   - Order items
   - Total amount
   - Status
   - Order date

### User Management

1. Access Django admin at `/admin/`
2. Manage users:
   - View all users
   - Change user roles
   - Activate/deactivate accounts
   - Reset passwords

## FAQs

### General Questions

**Q: Can I change my account type after registration?**
A: No, account types cannot be changed after registration. Contact admin if you need to change your role.

**Q: How do I reset my password?**
A: Currently, password reset must be done through the admin panel. Contact support or use the "Change Password" feature if you're logged in.

**Q: Can I order from multiple restaurants in one order?**
A: No, each order is for one restaurant only. You'll need to place separate orders for different restaurants.

### Customer Questions

**Q: How long does delivery take?**
A: Delivery times vary by restaurant. Contact the restaurant directly for estimated delivery times.

**Q: Can I cancel an order?**
A: Contact the restaurant directly to cancel an order. Once an order is marked as "Preparing" or later, cancellation may not be possible.

**Q: What payment methods are accepted?**
A: Currently, the system tracks orders. Payment is handled directly with the restaurant (cash on delivery, card, etc.).

**Q: How do I track my order?**
A: Go to "My Orders" and view the status of your order. The restaurant owner updates the status as your order progresses.

### Restaurant Owner Questions

**Q: How do I add my restaurant?**
A: Register as a restaurant owner, then create your restaurant profile through the restaurant management interface.

**Q: Can I edit my restaurant information?**
A: Yes, you can edit all restaurant details including name, description, address, and contact information.

**Q: How do I update order status?**
A: Go to your orders page, find the order, and update its status using the status dropdown or buttons.

**Q: Can I delete a dish?**
A: Yes, you can delete dishes. However, dishes that are part of existing orders should be marked as unavailable instead of deleted.

**Q: How do I upload a menu card?**
A: Go to restaurant settings and upload a menu card image. Supported formats: JPG, PNG, PDF.

### Admin Questions

**Q: How do I create an admin account?**
A: Use Django's createsuperuser command: `python manage.py createsuperuser`. Then set the role to "admin" in the admin panel.

**Q: Can I delete categories/food types that are in use?**
A: No, categories and food types that are associated with dishes cannot be deleted. You must first remove or reassign the dishes.

**Q: How do I view system statistics?**
A: The admin dashboard shows key statistics. For detailed reports, use the "Reports" section.

## Support

For additional help:
- Check the documentation in the `/docs/` folder
- Contact system administrator
- Review error messages carefully
- Check that you're using the correct account type for the feature you're trying to access

## Tips & Best Practices

### For Customers:
- Keep your delivery address updated
- Add special instructions for dietary restrictions
- Check order status regularly
- Save your favorite restaurants

### For Restaurant Owners:
- Keep menu items updated
- Update order status promptly
- Upload high-quality dish images
- Respond to customer inquiries quickly

### For Admins:
- Regularly review and update categories
- Monitor system reports
- Keep food types relevant to your market
- Review user accounts periodically

