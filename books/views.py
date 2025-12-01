from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q, Sum, Count
from django.utils.text import slugify
from django.contrib.admin.views.decorators import staff_member_required
from django.utils import timezone
from datetime import timedelta, datetime
from decimal import Decimal
import json

from .models import Category, Product, Cart, CartItem, Order, OrderItem


# ============ Authentication Views ============

def register(request):
    """User registration"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        # Validation
        if not username or not email or not password:
            messages.error(request, 'All fields are required.')
            return render(request, 'register.html')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'register.html')

        if len(password) < 6:
            messages.error(request, 'Password must be at least 6 characters.')
            return render(request, 'register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'register.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')
            return render(request, 'register.html')

        # Create user
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        
        # Create cart for user
        Cart.objects.create(user=user)
        
        messages.success(request, 'Registration successful! Please login.')
        return redirect('login')

    return render(request, 'register.html')


def user_login(request):
    """User login"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if not username or not password:
            messages.error(request, 'Please enter username and password.')
            return render(request, 'login.html')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # Ensure user has a cart
            Cart.objects.get_or_create(user=user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')


def user_logout(request):
    """User logout"""
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')


# ============ Product Views ============

def home(request):
    """Home page with featured products"""
    categories = Category.objects.all()
    featured_products = Product.objects.filter(is_featured=True, status='in_stock')[:8]
    recent_products = Product.objects.filter(status='in_stock')[:12]
    
    context = {
        'categories': categories,
        'featured_products': featured_products,
        'recent_products': recent_products,
    }
    return render(request, 'index.html', context)


def products_list(request):
    """Products listing with filters and search"""
    products = Product.objects.filter(status='in_stock')
    categories = Category.objects.all()
    
    # Search
    search_query = request.GET.get('q', '').strip()
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )

    # Category filter
    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)

    # Price sort
    sort = request.GET.get('sort', 'latest')
    if sort == 'price_low':
        products = products.order_by('price')
    elif sort == 'price_high':
        products = products.order_by('-price')
    elif sort == 'rating':
        products = products.order_by('-rating')
    else:
        products = products.order_by('-created_at')

    # Pagination
    from django.core.paginator import Paginator
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
        'sort': sort,
    }
    return render(request, 'products.html', context)


def product_detail(request, pk):
    """Product detail page"""
    product = get_object_or_404(Product, pk=pk)
    related_products = Product.objects.filter(
        category=product.category,
        status='in_stock'
    ).exclude(pk=pk)[:4]

    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'product_detail.html', context)


# ============ Cart Views ============

@login_required(login_url='login')
def view_cart(request):
    """View shopping cart"""
    cart, created = Cart.objects.get_or_create(user=request.user)
    
    context = {
        'cart': cart,
        'items': cart.items.all(),
    }
    return render(request, 'cart.html', context)


@login_required(login_url='login')
def add_to_cart(request):
    """Add product to cart (AJAX)"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            product_id = data.get('product_id')
            quantity = int(data.get('quantity', 1))

            if quantity < 1:
                return JsonResponse({'success': False, 'message': 'Invalid quantity'})

            product = get_object_or_404(Product, pk=product_id)
            
            if quantity > product.quantity_in_stock:
                return JsonResponse({
                    'success': False,
                    'message': f'Only {product.quantity_in_stock} items available'
                })

            cart = Cart.objects.get_or_create(user=request.user)[0]
            cart_item, created = CartItem.objects.get_or_create(
                cart=cart,
                product=product
            )

            if not created:
                cart_item.quantity += quantity
            else:
                cart_item.quantity = quantity
            
            cart_item.save()

            return JsonResponse({
                'success': True,
                'message': f'Added {product.name} to cart',
                'cart_total': str(cart.total_price),
                'cart_items': cart.total_items,
            })

        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})

    return JsonResponse({'success': False, 'message': 'Invalid request'})


@login_required(login_url='login')
def remove_from_cart(request, item_id):
    """Remove item from cart"""
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    cart_item.delete()
    messages.success(request, 'Item removed from cart.')
    return redirect('view_cart')


@login_required(login_url='login')
def update_cart_item(request):
    """Update cart item quantity (AJAX)"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            item_id = data.get('item_id')
            quantity = int(data.get('quantity', 1))

            if quantity < 1:
                return JsonResponse({'success': False, 'message': 'Invalid quantity'})

            cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
            
            if quantity > cart_item.product.quantity_in_stock:
                return JsonResponse({
                    'success': False,
                    'message': f'Only {cart_item.product.quantity_in_stock} items available'
                })

            cart_item.quantity = quantity
            cart_item.save()

            cart = cart_item.cart
            return JsonResponse({
                'success': True,
                'item_total': str(cart_item.get_total_price()),
                'cart_total': str(cart.total_price),
                'cart_items': cart.total_items,
            })

        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})

    return JsonResponse({'success': False, 'message': 'Invalid request'})


# ============ Checkout & Order Views ============

@login_required(login_url='login')
def checkout(request):
    """Checkout page"""
    cart = get_object_or_404(Cart, user=request.user)
    
    if cart.items.count() == 0:
        messages.error(request, 'Your cart is empty.')
        return redirect('view_cart')

    if request.method == 'POST':
        shipping_address = request.POST.get('shipping_address', '').strip()
        phone = request.POST.get('phone', '').strip()
        notes = request.POST.get('notes', '').strip()

        # Validation
        if not shipping_address or not phone:
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'checkout.html', {'cart': cart})

        if not phone.isdigit() or len(phone) < 10:
            messages.error(request, 'Please enter a valid phone number.')
            return render(request, 'checkout.html', {'cart': cart})

        # Create order
        order_number = f"ORD-{request.user.id}-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        order = Order.objects.create(
            user=request.user,
            order_number=order_number,
            total_price=cart.total_price,
            shipping_address=shipping_address,
            phone=phone,
            notes=notes,
        )

        # Create order items
        for cart_item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                quantity=cart_item.quantity,
                price=cart_item.product.discounted_price,
            )

        # Clear cart
        cart.items.all().delete()

        messages.success(request, f'Order placed successfully! Order number: {order_number}')
        return redirect('order_detail', order_id=order.id)

    context = {
        'cart': cart,
    }
    return render(request, 'checkout.html', context)


@login_required(login_url='login')
def order_detail(request, order_id):
    """Order detail page"""
    order = get_object_or_404(Order, id=order_id, user=request.user)

    context = {
        'order': order,
        'items': order.items.all(),
    }
    return render(request, 'order_detail.html', context)


@login_required(login_url='login')
def my_orders(request):
    """View all user orders"""
    orders = Order.objects.filter(user=request.user)

    context = {
        'orders': orders,
    }
    return render(request, 'my_orders.html', context)


@login_required(login_url='login')
def user_profile(request):
    """User profile page with account information"""
    user = request.user
    orders = Order.objects.filter(user=user).order_by('-created_at')[:5]
    
    if request.method == 'POST':
        # Update profile
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip()
        
        # Validation
        if not first_name or not last_name or not email:
            messages.error(request, 'Please fill in all fields.')
            return redirect('user_profile')
        
        # Check if email is already used by another user
        if email != user.email and User.objects.filter(email=email).exists():
            messages.error(request, 'Email already in use.')
            return redirect('user_profile')
        
        # Update user
        user.first_name = first_name
        user.last_name = last_name
        user.email = email
        user.save()
        
        messages.success(request, 'Profile updated successfully!')
        return redirect('user_profile')
    
    context = {
        'user': user,
        'recent_orders': orders,
        'total_orders': Order.objects.filter(user=user).count(),
        'total_spent': sum(o.total_price for o in Order.objects.filter(user=user)),
    }
    return render(request, 'profile.html', context)


@login_required(login_url='login')
def change_password(request):
    """Change password page"""
    
    if request.method == 'POST':
        old_password = request.POST.get('old_password', '')
        new_password = request.POST.get('new_password', '')
        confirm_password = request.POST.get('confirm_password', '')
        
        user = request.user
        
        # Validate old password
        if not user.check_password(old_password):
            messages.error(request, 'Current password is incorrect.')
            return redirect('change_password')
        
        # Validate new password
        if len(new_password) < 6:
            messages.error(request, 'Password must be at least 6 characters.')
            return redirect('change_password')
        
        if new_password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('change_password')
        
        # Update password
        user.set_password(new_password)
        user.save()
        update_session_auth_hash(request, user)
        
        messages.success(request, 'Password changed successfully!')
        return redirect('user_profile')
    
    return render(request, 'change_password.html')


# ============ Admin Dashboard Views ============



@staff_member_required(login_url='login')
def admin_dashboard(request):
    """Admin dashboard with statistics"""
    
    # Total Statistics
    total_products = Product.objects.count()
    total_categories = Category.objects.count()
    total_orders = Order.objects.count()
    total_users = User.objects.exclude(is_staff=True).count()
    
    # Revenue Statistics
    total_revenue = Order.objects.aggregate(Sum('total_price'))['total_price__sum'] or Decimal('0.00')
    
    # Recent Orders
    recent_orders = Order.objects.select_related('user').order_by('-created_at')[:10]
    
    # Best Selling Products
    best_selling = OrderItem.objects.values('product__name').annotate(
        total_qty=Count('quantity'),
        total_amount=Sum('price')
    ).order_by('-total_qty')[:5]
    
    # Low Stock Products
    low_stock = Product.objects.filter(quantity_in_stock__lt=10).order_by('quantity_in_stock')[:10]
    
    # Order Status Summary
    pending_orders = Order.objects.filter(status='pending').count()
    processing_orders = Order.objects.filter(status='processing').count()
    shipped_orders = Order.objects.filter(status='shipped').count()
    delivered_orders = Order.objects.filter(status='delivered').count()
    
    # Monthly Revenue (last 12 months)
    from django.utils import timezone
    from datetime import timedelta
    
    today = timezone.now().date()
    last_12_months = []
    monthly_revenue = []
    
    for i in range(11, -1, -1):
        month_start = today.replace(day=1) - timedelta(days=i*30)
        month_end = (month_start + timedelta(days=32)).replace(day=1)
        
        revenue = Order.objects.filter(
            created_at__date__gte=month_start,
            created_at__date__lt=month_end
        ).aggregate(Sum('total_price'))['total_price__sum'] or Decimal('0.00')
        
        last_12_months.append(month_start.strftime('%b'))
        monthly_revenue.append(float(revenue))
    
    context = {
        'total_products': total_products,
        'total_categories': total_categories,
        'total_orders': total_orders,
        'total_users': total_users,
        'total_revenue': total_revenue,
        'recent_orders': recent_orders,
        'best_selling': best_selling,
        'low_stock': low_stock,
        'pending_orders': pending_orders,
        'processing_orders': processing_orders,
        'shipped_orders': shipped_orders,
        'delivered_orders': delivered_orders,
        'last_12_months': last_12_months,
        'monthly_revenue': monthly_revenue,
    }
    
    return render(request, 'admin_dashboard.html', context)
