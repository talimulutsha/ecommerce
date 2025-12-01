# GroceryHub - E-commerce Grocery Website

A modern, fully-responsive e-commerce grocery website built with Django, HTML5, CSS3, and TailwindCSS. Features a clean UI, dynamic cart management, secure checkout, and customized Django Admin panel.

## 🌟 Features

### 🛒 Shopping Experience
- **Product Browsing**: Browse products by categories with advanced search and filtering
- **Product Details**: Detailed product information with images, pricing, discounts, and ratings
- **Dynamic Cart**: Add/remove items, update quantities with real-time updates via AJAX
- **Secure Checkout**: Multi-step checkout with address and payment information
- **Order Tracking**: View order history and detailed order status

### 🔐 Security Features
- CSRF protection on all forms
- Input validation and sanitization
- XSS prevention with Django template escaping
- SQL injection protection via Django ORM
- Secure password hashing
- HTTPS-ready configuration

### 📱 User Experience
- **Fully Responsive Design**: Works perfectly on mobile, tablet, and desktop
- **Modern UI**: Built with TailwindCSS for a sleek, professional appearance
- **Fast Loading**: Optimized assets and efficient database queries
- **SEO-Friendly**: Proper meta tags, semantic HTML, and structured data
- **Accessibility**: WCAG-compliant color schemes and form controls

### 👨‍💼 Admin Panel
- **Customized Dashboard**: Beautiful admin interface with custom displays
- **Product Management**: CRUD operations with bulk actions
- **Order Management**: Track orders with status updates
- **Category Management**: Organize products by categories
- **Advanced Filtering**: Search, filter, and sort capabilities
- **Analytics Display**: Visual representations of data

### 🎨 Features
- Multiple product categories (Vegetables, Dairy, Fruits, Grains, Snacks, Beverages)
- Product discount system
- Stock management
- Rating and reviews system
- Featured products showcase
- User authentication and authorization

## 🛠️ Tech Stack

**Backend:**
- Django 5.2.8
- Django ORM
- SQLite3 (development)

**Frontend:**
- HTML5
- CSS3
- TailwindCSS
- JavaScript (Vanilla)
- Fetch API for AJAX

**Security:**
- CSRF tokens
- Password hashing
- Input validation
- XSS protection

## 📋 Requirements

- Python 3.11+
- Django 5.2.8
- Other dependencies in `pyproject.toml`

## 🚀 Installation & Setup

### 1. Clone or Navigate to Project

```bash
cd "F:\ecommerce website"
```

### 2. Create Virtual Environment (if not already created)

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install django==5.2.8
# Or use the project's pyproject.toml
uv pip install -r requirements.txt
```

### 4. Configure Settings

The settings are already configured in `mysite/settings.py`:
- Database: SQLite3
- Templates: Using Django template engine with TailwindCSS CDN
- Security: CSRF protection, XSS prevention enabled
- Static files: Configured for development

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Test Data

```bash
python seed_data.py
```

This will create:
- Admin user: `admin` / `admin123`
- 6 product categories
- 12 sample products with various prices and discounts

### 7. Create Superuser (Optional - if not using seed data)

```bash
python manage.py createsuperuser
```

### 8. Run Development Server

```bash
python manage.py runserver
```

The site will be available at: `http://127.0.0.1:8000/`

## 📍 URLs & Pages

### Public Pages
- **Home**: `/` - Homepage with featured products
- **Products**: `/products/` - Product listing with filters
- **Product Detail**: `/product/<id>/` - Individual product page
- **Cart**: `/cart/` - Shopping cart

### Authentication
- **Login**: `/login/` - User login
- **Register**: `/register/` - New user registration
- **Logout**: `/logout/` - User logout

### Checkout & Orders
- **Checkout**: `/checkout/` - Checkout page (requires login)
- **Order Detail**: `/order/<id>/` - View order details
- **My Orders**: `/my-orders/` - User's order history

### Admin
- **Admin Panel**: `/admin/` - Django admin with customizations
- Credentials: `admin` / `admin123`

## 👥 User Roles

### Customer
- Browse products
- Search and filter
- Manage shopping cart
- Checkout
- View order history
- Track orders

### Admin (Staff)
- All customer features
- Access to admin panel
- Manage products (CRUD)
- Manage categories
- Manage orders and their statuses
- View analytics

## 🗄️ Database Models

### Category
- name, description, icon, slug
- Relationships: One-to-Many with Product

### Product
- category, name, description
- price, discount_percent, discounted_price
- quantity_in_stock, unit, status
- rating, reviews_count, image_url
- is_featured, created_at, updated_at
- Relationships: Many-to-One with Category

### User (Django built-in)
- Relationships: One-to-One with Cart, One-to-Many with Order

### Cart
- user, created_at, updated_at
- Methods: total_price, total_items
- Relationships: One-to-One with User

### CartItem
- cart, product, quantity, added_at
- Relationships: Many-to-One with Cart and Product

### Order
- user, order_number, status
- total_price, shipping_address, phone, notes
- created_at, updated_at
- Relationships: Many-to-One with User

### OrderItem
- order, product, quantity, price
- Relationships: Many-to-One with Order and Product

## 🔒 Security Implementation

### CSRF Protection
- All forms use `{% csrf_token %}`
- Fetch requests include X-CSRFToken header
- SessionMiddleware enabled

### Input Validation
- Server-side validation in all views
- Validators for:
  - Email format
  - Phone number (10+ digits)
  - Password strength (6+ characters)
  - Quantity (positive integers)
  - Prices (positive decimals)

### XSS Prevention
- Django template auto-escaping enabled
- Form data escaped before rendering
- No inline JavaScript in templates

### SQL Injection Prevention
- Django ORM parameterized queries
- No raw SQL queries
- Model fields with validators

### Password Security
- Django password hashing (PBKDF2)
- Session cookies marked as HttpOnly
- CSRF cookies secure

## 📦 Project Structure

```
ecommerce website/
├── books/                          # Django app
│   ├── migrations/                # Database migrations
│   ├── admin.py                  # Customized admin panel
│   ├── models.py                 # Database models
│   ├── views.py                  # View logic
│   ├── urls.py                   # App URLs
│   └── apps.py
├── mysite/                         # Project configuration
│   ├── settings.py               # Django settings
│   ├── urls.py                   # Main URL router
│   ├── asgi.py                  # ASGI config
│   └── wsgi.py                  # WSGI config
├── templates/                      # HTML templates
│   ├── base.html                 # Base template
│   ├── index.html                # Home page
│   ├── products.html             # Products list
│   ├── product_detail.html       # Product detail
│   ├── login.html                # Login page
│   ├── register.html             # Registration page
│   ├── cart.html                 # Shopping cart
│   ├── checkout.html             # Checkout page
│   ├── order_detail.html         # Order details
│   └── my_orders.html            # User orders
├── static/                         # Static files
│   ├── css/                      # Custom CSS
│   └── js/                       # JavaScript files
├── db.sqlite3                      # SQLite database
├── manage.py                       # Django management
├── seed_data.py                    # Test data script
└── pyproject.toml                  # Project dependencies
```

## 🎨 Customization

### Changing Colors
Edit the color scheme in `base.html`:
- Primary: `emerald-600` 
- Secondary: `gray-*`
- Accents: `red-*`, `yellow-*`

### Adding Products
Use Django admin at `/admin/` or the seed_data.py script

### Modifying Categories
Edit or add categories in Django admin

### Custom CSS
Add custom styles in `static/css/style.css`

## 📊 Features Demonstration

### Search & Filter
- Search by product name or description
- Filter by category
- Sort by price, rating, or newest

### Dynamic Cart
- Add items with quantity selection
- Update quantities in real-time
- Remove items
- See total price automatically update

### Checkout Process
1. Review cart items
2. Enter shipping address
3. Enter contact phone
4. Optional delivery instructions
5. Select payment method (Cash on Delivery available)
6. Place order

### Order Tracking
- View all past orders
- See order status (Pending, Processing, Shipped, Delivered)
- View order details and items
- Track delivery timeline

## 🐛 Troubleshooting

### Static files not loading
```bash
python manage.py collectstatic --noinput
```

### Database errors
```bash
python manage.py migrate --fake-initial
python manage.py migrate
```

### Port already in use
```bash
python manage.py runserver 8001
```

### Creating new superuser
```bash
python manage.py createsuperuser
```

## 📈 Performance Tips

1. **Database Queries**: Use `select_related()` and `prefetch_related()` for foreign keys
2. **Caching**: Implement Redis for session storage in production
3. **Compression**: Enable GZIP compression
4. **CDN**: Serve static files from CDN in production
5. **Database**: Use PostgreSQL instead of SQLite for production

## 🚢 Deployment

### Before Deployment
1. Set `DEBUG = False` in settings.py
2. Set proper `ALLOWED_HOSTS`
3. Generate secure `SECRET_KEY`
4. Set `SECURE_SSL_REDIRECT = True`
5. Configure database (PostgreSQL recommended)
6. Set up environment variables

### Deployment Options
- Heroku
- PythonAnywhere
- AWS EC2
- DigitalOcean
- Google Cloud Platform

## 📝 License

This project is open-source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## 📞 Support

For issues or questions, please contact: `info@groceryhub.com`

## ✨ Credits

Built with Django, TailwindCSS, and ❤️

---

**Happy Shopping! 🛒**
