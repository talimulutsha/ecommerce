import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.contrib.auth.models import User
from books.models import Category, Product

# Create superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@groceryhub.com', 'admin123')
    print("✓ Admin user created: admin / admin123")
else:
    print("✓ Admin user already exists")

# Categories
categories_data = [
    {'name': 'Vegetables', 'icon': '🥕', 'slug': 'vegetables', 'description': 'Fresh vegetables'},
    {'name': 'Dairy & Eggs', 'icon': '🥛', 'slug': 'dairy-eggs', 'description': 'Milk, cheese, eggs'},
    {'name': 'Fruits', 'icon': '🍎', 'slug': 'fruits', 'description': 'Fresh fruits'},
    {'name': 'Grains & Cereals', 'icon': '🌾', 'slug': 'grains-cereals', 'description': 'Rice, wheat, cereals'},
    {'name': 'Snacks', 'icon': '🍿', 'slug': 'snacks', 'description': 'Snacks and chips'},
    {'name': 'Beverages', 'icon': '🧃', 'slug': 'beverages', 'description': 'Drinks and juices'},
]

for cat_data in categories_data:
    category, created = Category.objects.get_or_create(
        name=cat_data['name'],
        defaults={
            'icon': cat_data['icon'],
            'slug': cat_data['slug'],
            'description': cat_data['description'],
        }
    )
    if created:
        print(f"✓ Created category: {category.name}")

# Products
products_data = [
    # Vegetables
    {
        'category': 'Vegetables',
        'name': 'Organic Carrots',
        'description': 'Fresh, locally sourced organic carrots packed with nutrients',
        'price': 3.99,
        'discount_percent': 10,
        'quantity_in_stock': 50,
        'unit': 'kg',
        'status': 'in_stock',
        'rating': 4.8,
        'reviews_count': 234,
        'is_featured': True,
    },
    {
        'category': 'Vegetables',
        'name': 'Fresh Broccoli',
        'description': 'Green broccoli heads, fresh from farm',
        'price': 4.99,
        'discount_percent': 0,
        'quantity_in_stock': 35,
        'unit': 'kg',
        'status': 'in_stock',
        'rating': 4.6,
        'reviews_count': 156,
        'is_featured': False,
    },
    # Dairy
    {
        'category': 'Dairy & Eggs',
        'name': 'Whole Milk',
        'description': '1L pure whole milk, rich and creamy',
        'price': 2.99,
        'discount_percent': 5,
        'quantity_in_stock': 60,
        'unit': 'liter',
        'status': 'in_stock',
        'rating': 4.7,
        'reviews_count': 389,
        'is_featured': True,
    },
    {
        'category': 'Dairy & Eggs',
        'name': 'Free-Range Eggs',
        'description': 'Dozen free-range eggs from happy chickens',
        'price': 5.49,
        'discount_percent': 15,
        'quantity_in_stock': 45,
        'unit': 'dozen',
        'status': 'in_stock',
        'rating': 4.9,
        'reviews_count': 512,
        'is_featured': True,
    },
    # Fruits
    {
        'category': 'Fruits',
        'name': 'Fresh Apples',
        'description': 'Crisp red apples, perfect for snacking',
        'price': 4.99,
        'discount_percent': 0,
        'quantity_in_stock': 40,
        'unit': 'kg',
        'status': 'in_stock',
        'rating': 4.5,
        'reviews_count': 278,
        'is_featured': False,
    },
    {
        'category': 'Fruits',
        'name': 'Bananas',
        'description': 'Yellow ripe bananas, rich in potassium',
        'price': 2.49,
        'discount_percent': 20,
        'quantity_in_stock': 70,
        'unit': 'kg',
        'status': 'in_stock',
        'rating': 4.6,
        'reviews_count': 445,
        'is_featured': True,
    },
    # Grains
    {
        'category': 'Grains & Cereals',
        'name': 'Premium Basmati Rice',
        'description': 'Long grain basmati rice, 2kg pack',
        'price': 12.99,
        'discount_percent': 10,
        'quantity_in_stock': 25,
        'unit': 'kg',
        'status': 'in_stock',
        'rating': 4.8,
        'reviews_count': 567,
        'is_featured': True,
    },
    {
        'category': 'Grains & Cereals',
        'name': 'Whole Wheat Flour',
        'description': 'Nutritious whole wheat flour, 1kg',
        'price': 3.99,
        'discount_percent': 0,
        'quantity_in_stock': 30,
        'unit': 'kg',
        'status': 'in_stock',
        'rating': 4.4,
        'reviews_count': 234,
        'is_featured': False,
    },
    # Snacks
    {
        'category': 'Snacks',
        'name': 'Crunchy Potato Chips',
        'description': 'Delicious salted potato chips, 200g bag',
        'price': 2.99,
        'discount_percent': 25,
        'quantity_in_stock': 100,
        'unit': 'piece',
        'status': 'in_stock',
        'rating': 4.3,
        'reviews_count': 456,
        'is_featured': False,
    },
    {
        'category': 'Snacks',
        'name': 'Almonds',
        'description': 'Roasted and salted almonds, 500g',
        'price': 8.99,
        'discount_percent': 0,
        'quantity_in_stock': 20,
        'unit': 'kg',
        'status': 'in_stock',
        'rating': 4.9,
        'reviews_count': 789,
        'is_featured': True,
    },
    # Beverages
    {
        'category': 'Beverages',
        'name': 'Fresh Orange Juice',
        'description': '100% fresh orange juice, 1L bottle',
        'price': 3.99,
        'discount_percent': 0,
        'quantity_in_stock': 50,
        'unit': 'liter',
        'status': 'in_stock',
        'rating': 4.7,
        'reviews_count': 345,
        'is_featured': False,
    },
    {
        'category': 'Beverages',
        'name': 'Bottled Water',
        'description': 'Pure bottled water, 12-pack bottles',
        'price': 4.99,
        'discount_percent': 30,
        'quantity_in_stock': 80,
        'unit': 'pack',
        'status': 'in_stock',
        'rating': 4.5,
        'reviews_count': 123,
        'is_featured': True,
    },
]

for prod_data in products_data:
    category = Category.objects.get(name=prod_data['category'])
    product, created = Product.objects.get_or_create(
        name=prod_data['name'],
        defaults={
            'category': category,
            'description': prod_data['description'],
            'price': prod_data['price'],
            'discount_percent': prod_data['discount_percent'],
            'quantity_in_stock': prod_data['quantity_in_stock'],
            'unit': prod_data['unit'],
            'status': prod_data['status'],
            'rating': prod_data['rating'],
            'reviews_count': prod_data['reviews_count'],
            'is_featured': prod_data['is_featured'],
        }
    )
    if created:
        print(f"✓ Created product: {product.name}")

print("\n✨ Database setup complete!")
print("\n📊 Summary:")
print(f"  - Categories: {Category.objects.count()}")
print(f"  - Products: {Product.objects.count()}")
print(f"  - Users: {User.objects.count()}")
