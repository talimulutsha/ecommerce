from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Product, Cart, CartItem, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Category admin with custom display"""
    list_display = ('name', 'icon', 'product_count', 'created_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at',)

    def product_count(self, obj):
        """Display product count for category"""
        count = obj.products.count()
        return format_html(
            '<span style="background-color: #4CAF50; color: white; padding: 3px 8px; border-radius: 3px;">{}</span>',
            count
        )
    product_count.short_description = 'Products'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Product admin with custom display and filters"""
    list_display = (
        'name',
        'category',
        'formatted_price',
        'formatted_discount',
        'quantity_display',
        'status_badge',
        'rating_display',
        'is_featured',
    )
    list_filter = (
        'category',
        'status',
        'is_featured',
        'created_at',
        'discount_percent',
    )
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at', 'discounted_price')
    fieldsets = (
        ('Basic Information', {
            'fields': ('category', 'name', 'description', 'unit')
        }),
        ('Pricing', {
            'fields': ('price', 'discount_percent', 'discounted_price')
        }),
        ('Inventory', {
            'fields': ('quantity_in_stock', 'status')
        }),
        ('Marketing', {
            'fields': ('image_url', 'rating', 'reviews_count', 'is_featured')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def formatted_price(self, obj):
        """Display formatted price"""
        return f"${obj.price}"
    formatted_price.short_description = 'Price'

    def formatted_discount(self, obj):
        """Display formatted discount"""
        if obj.discount_percent > 0:
            return format_html(
                '<span style="color: red; font-weight: bold;">{}%</span>',
                obj.discount_percent
            )
        return '-'
    formatted_discount.short_description = 'Discount'

    def quantity_display(self, obj):
        """Display quantity with color coding"""
        if obj.quantity_in_stock == 0:
            color = 'red'
            label = 'Out of Stock'
        elif obj.quantity_in_stock < 10:
            color = 'orange'
            label = f'Low: {obj.quantity_in_stock}'
        else:
            color = 'green'
            label = f'In Stock: {obj.quantity_in_stock}'

        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px;">{}</span>',
            color, label
        )
    quantity_display.short_description = 'Stock'

    def status_badge(self, obj):
        """Display status badge"""
        colors = {
            'in_stock': '#4CAF50',
            'low_stock': '#FF9800',
            'out_of_stock': '#F44336',
        }
        color = colors.get(obj.status, '#2196F3')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px;">{}</span>',
            color, obj.get_status_display()
        )
    status_badge.short_description = 'Status'

    def rating_display(self, obj):
        """Display rating with stars"""
        stars = '⭐' * int(obj.rating)
        return format_html(
            '{} ({} reviews)',
            stars, obj.reviews_count
        )
    rating_display.short_description = 'Rating'


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    """Cart admin with custom display"""
    list_display = ('user', 'total_items', 'formatted_total_price', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('user', 'created_at', 'updated_at', 'get_items')

    def formatted_total_price(self, obj):
        """Display formatted total price"""
        return f"${obj.total_price}"
    formatted_total_price.short_description = 'Total Price'

    def total_items(self, obj):
        """Display total items count"""
        return obj.total_items
    total_items.short_description = 'Items'

    def get_items(self, obj):
        """Display cart items"""
        items = obj.items.all()
        html = '<ul style="list-style-type: none; padding: 0;">'
        for item in items:
            html += f'<li>{item.product.name} x {item.quantity}</li>'
        html += '</ul>'
        return format_html(html)
    get_items.short_description = 'Items'


class CartItemInline(admin.TabularInline):
    """Inline cart items for cart admin"""
    model = CartItem
    extra = 0
    readonly_fields = ('added_at',)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """Order admin with custom display"""
    list_display = (
        'order_number',
        'user',
        'status_badge',
        'formatted_total_price',
        'created_at',
    )
    list_filter = ('status', 'created_at', 'user')
    search_fields = ('order_number', 'user__username', 'user__email', 'phone')
    readonly_fields = ('order_number', 'created_at', 'updated_at', 'get_items')
    fieldsets = (
        ('Order Information', {
            'fields': ('order_number', 'user', 'status')
        }),
        ('Customer Information', {
            'fields': ('phone', 'shipping_address', 'notes')
        }),
        ('Pricing', {
            'fields': ('total_price',)
        }),
        ('Order Items', {
            'fields': ('get_items',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def formatted_total_price(self, obj):
        """Display formatted total price"""
        return f"${obj.total_price}"
    formatted_total_price.short_description = 'Total'

    def status_badge(self, obj):
        """Display status badge"""
        colors = {
            'pending': '#FFC107',
            'processing': '#2196F3',
            'shipped': '#9C27B0',
            'delivered': '#4CAF50',
            'cancelled': '#F44336',
        }
        color = colors.get(obj.status, '#2196F3')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px;">{}</span>',
            color, obj.get_status_display()
        )
    status_badge.short_description = 'Status'

    def get_items(self, obj):
        """Display order items"""
        items = obj.items.all()
        html = '<table style="width: 100%; border-collapse: collapse;">'
        html += '<tr style="background-color: #f0f0f0;"><th style="padding: 8px;">Product</th><th style="padding: 8px;">Qty</th><th style="padding: 8px;">Price</th><th style="padding: 8px;">Total</th></tr>'
        for item in items:
            html += f'<tr><td style="padding: 8px;">{item.product.name}</td><td style="padding: 8px;">{item.quantity}</td><td style="padding: 8px;">${item.price}</td><td style="padding: 8px;">${item.total_price}</td></tr>'
        html += '</table>'
        return format_html(html)
    get_items.short_description = 'Items'


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    """OrderItem admin"""
    list_display = ('order', 'product', 'quantity', 'price', 'total_price')
    list_filter = ('order__created_at', 'order__status')
    search_fields = ('order__order_number', 'product__name')
    readonly_fields = ('order', 'product', 'quantity', 'price')
