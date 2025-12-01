import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.test import Client
from books.models import Product, Cart, CartItem
from django.contrib.auth.models import User

client = Client()

# 1) Ensure a sample product exists
product = Product.objects.first()
print('Product exists:', bool(product), product.id if product else None)

# 2) Register a new user via POST
username = 'testuser'
email = 'testuser@example.com'
password = 'testpass123'

resp = client.post('/register/', {
    'username': username,
    'email': email,
    'password': password,
    'confirm_password': password,
})
print('Register status code:', resp.status_code)

# Check user exists
user_exists = User.objects.filter(username=username).exists()
print('User created:', user_exists)

# 3) Login via client
login = client.post('/login/', {'username': username, 'password': password})
print('Login status code:', login.status_code)

# 4) Add to cart (simulate AJAX JSON request)
if product and user_exists:
    # Need to use the same session from client after login
    # Get the user object
    user = User.objects.get(username=username)
    # Login using client.login to set session
    client.login(username=username, password=password)
    import json
    resp = client.post('/add-to-cart/', data=json.dumps({'product_id': product.id, 'quantity': 1}), content_type='application/json')
    print('Add to cart response:', resp.status_code, resp.content)
    # Verify cart
    cart = Cart.objects.filter(user=user).first()
    if cart:
        print('Cart total items:', cart.total_items, 'total price:', cart.total_price)
    else:
        print('No cart found for user')
else:
    print('Skipping add to cart; no product or user')
