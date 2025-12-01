# GroceryHub - Complete Setup Guide

## 📋 Table of Contents
1. [Quick Start](#quick-start)
2. [Installation](#installation)
3. [Database Setup](#database-setup)
4. [Admin Setup](#admin-setup)
5. [Running the Server](#running-the-server)
6. [Features Overview](#features-overview)
7. [Troubleshooting](#troubleshooting)
8. [Deployment](#deployment)

## 🚀 Quick Start

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)
- Git (optional)

### 1. Navigate to Project Directory
```bash
cd "F:\ecommerce website"
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Django
```bash
pip install django==5.2.8
```

### 4. Run Migrations
```bash
python manage.py migrate
```

### 5. Create Test Data
```bash
python seed_data.py
```

### 6. Start Server
```bash
python manage.py runserver
```

Visit: **http://127.0.0.1:8000/**

---

## 📦 Installation

### Step 1: Setup Python Environment

```bash
# Check Python version
python --version  # Should be 3.11+

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install django==5.2.8
# Or if pyproject.toml exists:
pip install -e .
```

### Step 3: Clone/Navigate to Project

```bash
cd "F:\ecommerce website"
```

---

## 🗄️ Database Setup

### Step 1: Apply Migrations

```bash
# Create migrations for models
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate
```

### Step 2: Create Superuser (Optional)

If you want to create your own admin account:

```bash
python manage.py createsuperuser
# Follow prompts:
# Username: admin
# Email: admin@example.com
# Password: ••••••••
# Password (again): ••••••••
```

### Step 3: Load Sample Data

```bash
python seed_data.py
```

This will create:
- **Admin User**: `admin` / `admin123`
- **6 Categories**: Vegetables, Dairy, Fruits, Grains, Snacks, Beverages
- **12 Sample Products**: With pricing, discounts, and stock info

---

## 👨‍💼 Admin Setup

### Access Admin Panel

1. Start the server: `python manage.py runserver`
2. Navigate to: `http://127.0.0.1:8000/admin/`
3. Login with: `admin` / `admin123`

### Admin Dashboard

**New Feature**: Custom Admin Dashboard at `/admin-dashboard/`

Features:
- ✅ Total revenue, orders, products
- ✅ Order status breakdown
- ✅ Best-selling products
- ✅ Low stock alerts
- ✅ Recent orders
- ✅ Quick action buttons

Access: `http://127.0.0.1:8000/admin-dashboard/`

### Customizing Admin Panel

Edit `books/admin.py` to:
- Add fields to display
- Create custom filters
- Add search functionality
- Format columns

---

## 🏃 Running the Server

### Development Server

```bash
python manage.py runserver
```

**Output:**
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### Run on Different Port

```bash
python manage.py runserver 8001
```

### Run on Network Interface

```bash
python manage.py runserver 0.0.0.0:8000
```

---

## 🎯 Features Overview

### 1. User Management

#### Registration
- **URL**: `/register/`
- **Features**:
  - Username validation
  - Email validation
  - Password strength check
  - Automatic cart creation

#### Login
- **URL**: `/login/`
- **Features**:
  - Remember me option
  - Session management
  - Redirect to intended page

#### Profile
- **URL**: `/profile/`
- **Features**:
  - Edit account information
  - View order history
  - Account statistics
  - Member level badge

#### Change Password
- **URL**: `/change-password/`
- **Features**:
  - Current password verification
  - Password strength requirements
  - Session refresh

### 2. Product Management

#### Home Page
- **URL**: `/`
- **Features**:
  - Featured products
  - Latest products
  - Category shortcuts
  - Search bar

#### Products List
- **URL**: `/products/`
- **Features**:
  - Category filter
  - Price sorting
  - Search functionality
  - Pagination

#### Product Detail
- **URL**: `/product/<id>/`
- **Features**:
  - Product images
  - Pricing & discounts
  - Stock availability
  - Related products
  - Add to cart with quantity

### 3. Shopping Cart

#### View Cart
- **URL**: `/cart/`
- **Features**:
  - View all items
  - Update quantities
  - Remove items
  - Real-time total calculation

#### Add to Cart (AJAX)
- **Endpoint**: `/add-to-cart/`
- **Method**: POST
- **Data**: `{product_id, quantity}`
- **Response**: `{success, message, cart_total, cart_items}`

#### Update Cart (AJAX)
- **Endpoint**: `/update-cart/`
- **Method**: POST
- **Data**: `{item_id, quantity}`
- **Response**: `{success, item_total, cart_total}`

### 4. Checkout & Orders

#### Checkout
- **URL**: `/checkout/`
- **Features**:
  - Shipping address entry
  - Phone number validation
  - Delivery instructions
  - Payment method selection (COD)
  - Order summary

#### Order Detail
- **URL**: `/order/<id>/`
- **Features**:
  - Order information
  - Status tracking
  - Item details
  - Delivery timeline

#### My Orders
- **URL**: `/my-orders/`
- **Features**:
  - All user orders
  - Status filtering
  - Quick view details
  - Order history

### 5. Admin Dashboard

#### Statistics
- Total products, orders, users, revenue
- Monthly revenue chart
- Order status breakdown

#### Best Selling Products
- Top 5 products by quantity
- Revenue per product
- Quick links to edit

#### Low Stock Alerts
- Products with < 10 items
- Quick action to restock
- Stock level display

#### Recent Orders
- Last 10 orders
- Status indicators
- Customer information
- Quick access to details

---

## 🔐 Security Features

### Implemented

✅ **CSRF Protection**
- All forms include CSRF token
- Fetch requests validated

✅ **Input Validation**
- Email format validation
- Phone number validation (10+ digits)
- Password strength requirements
- SQL injection prevention via ORM

✅ **XSS Prevention**
- Django template auto-escaping
- Form data sanitization
- No inline JavaScript

✅ **Password Security**
- PBKDF2 hashing
- Secure password change
- Session management

✅ **HTTPS Ready**
- Secure cookie settings
- X-Frame-Options
- Security headers

### Configuration

Edit `mysite/settings.py` to enable production security:

```python
# Production Settings
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
SECURE_SSL_REDIRECT = True
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31536000
```

---

## 🐛 Troubleshooting

### Issue: "Module not found" or "No module named 'django'"

**Solution:**
```bash
# Make sure virtual environment is activated
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Install Django
pip install django==5.2.8
```

### Issue: "Database locked" error

**Solution:**
```bash
# Delete database and restart
rm db.sqlite3
python manage.py migrate
python seed_data.py
```

### Issue: Static files not loading

**Solution:**
```bash
python manage.py collectstatic --noinput
```

### Issue: Port 8000 already in use

**Solution:**
```bash
# Use different port
python manage.py runserver 8001
```

### Issue: "No such table" error

**Solution:**
```bash
python manage.py migrate
```

### Issue: Admin login not working

**Solution:**
```bash
# Create new superuser
python manage.py createsuperuser

# Or run seed script
python seed_data.py
```

---

## 📊 Database Models

### Category
```python
- id (Primary Key)
- name (CharField, unique)
- description (TextField)
- icon (CharField)
- slug (SlugField, unique)
- created_at (DateTimeField)
```

### Product
```python
- id (Primary Key)
- category (ForeignKey → Category)
- name (CharField)
- description (TextField)
- price (DecimalField)
- discount_percent (IntegerField)
- quantity_in_stock (IntegerField)
- unit (CharField)
- image_url (URLField)
- status (CharField: in_stock, low_stock, out_of_stock)
- rating (DecimalField)
- reviews_count (IntegerField)
- is_featured (BooleanField)
- created_at, updated_at (DateTimeField)
```

### Cart
```python
- id (Primary Key)
- user (OneToOneField → User)
- created_at, updated_at (DateTimeField)
```

### CartItem
```python
- id (Primary Key)
- cart (ForeignKey → Cart)
- product (ForeignKey → Product)
- quantity (IntegerField)
- added_at (DateTimeField)
```

### Order
```python
- id (Primary Key)
- user (ForeignKey → User)
- order_number (CharField, unique)
- status (CharField)
- total_price (DecimalField)
- shipping_address (TextField)
- phone (CharField)
- notes (TextField)
- created_at, updated_at (DateTimeField)
```

### OrderItem
```python
- id (Primary Key)
- order (ForeignKey → Order)
- product (ForeignKey → Product)
- quantity (IntegerField)
- price (DecimalField)
```

---

## 📁 Project Structure

```
ecommerce website/
├── books/                          # Main Django App
│   ├── migrations/                # Database Migrations
│   ├── __init__.py
│   ├── admin.py                  # Admin Customization
│   ├── apps.py
│   ├── models.py                 # Database Models
│   ├── tests.py
│   ├── urls.py                   # App URL Routing
│   └── views.py                  # Business Logic
│
├── mysite/                         # Django Project Config
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py               # Settings
│   ├── urls.py                   # Main URL Router
│   └── wsgi.py
│
├── templates/                      # HTML Templates
│   ├── base.html                 # Base Template
│   ├── index.html                # Home
│   ├── products.html             # Product List
│   ├── product_detail.html       # Product Detail
│   ├── login.html                # Login
│   ├── register.html             # Registration
│   ├── profile.html              # User Profile
│   ├── change_password.html      # Change Password
│   ├── cart.html                 # Shopping Cart
│   ├── checkout.html             # Checkout
│   ├── order_detail.html         # Order Details
│   ├── my_orders.html            # Order History
│   └── admin_dashboard.html      # Admin Dashboard
│
├── static/                         # Static Files
│   ├── css/
│   └── js/
│
├── db.sqlite3                      # SQLite Database
├── manage.py                       # Django Manager
├── seed_data.py                    # Test Data Script
├── pyproject.toml                  # Dependencies
├── README.md                       # Project Readme
└── SETUP.md                        # This File
```

---

## 🚀 Deployment

### Deployment Checklist

- [ ] Set `DEBUG = False` in settings
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Generate secure `SECRET_KEY`
- [ ] Use environment variables for secrets
- [ ] Configure database (PostgreSQL recommended)
- [ ] Set up static file serving
- [ ] Enable HTTPS
- [ ] Configure CORS
- [ ] Set up email backend
- [ ] Create `.env` file
- [ ] Run `collectstatic`
- [ ] Test thoroughly

### Heroku Deployment

```bash
# Install Heroku CLI
# Create Heroku account

# Initialize Heroku app
heroku create your-app-name

# Set environment variables
heroku config:set DEBUG=False
heroku config:set ALLOWED_HOSTS=your-domain.com
heroku config:set SECRET_KEY=your-secret-key

# Deploy
git push heroku main
```

### PythonAnywhere

1. Upload code to PythonAnywhere
2. Create virtual environment
3. Configure Django app
4. Set up database
5. Run migrations
6. Reload web app

### AWS/DigitalOcean/GCP

Use with:
- **Gunicorn** as WSGI server
- **Nginx** as reverse proxy
- **PostgreSQL** for database
- **Redis** for caching

---

## 📞 Support

For issues or questions:
- Check the Troubleshooting section
- Review Django documentation
- Check admin panel for data

## 🎓 Learning Resources

- [Django Official Docs](https://docs.djangoproject.com/)
- [Django Rest Framework](https://www.django-rest-framework.org/)
- [TailwindCSS Documentation](https://tailwindcss.com/docs)
- [Python Best Practices](https://pep8.org/)

---

**Happy Coding! 🚀**
