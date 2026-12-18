
from django.contrib import admin
from .models import Order, OrderItem, Cart, CartItem


# ==========================================
# ORDER ITEM INLINE
# ==========================================

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('food_name', 'quantity', 'unit_price', 'subtotal')


# ==========================================
# ORDER ADMIN
# ==========================================

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'customer',
        'restaurant',
        'total_amount',
        'status',
        'created_at'
    )

    list_filter = ('status', 'created_at')
    search_fields = ('customer__username', 'restaurant__restaurant_name')
    readonly_fields = ('created_at',)
    inlines = [OrderItemInline]


# ==========================================
# CART ITEM INLINE
# ==========================================

class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


# ==========================================
# CART ADMIN
# ==========================================

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'customer',
        'restaurant',
        'created_at',
        'updated_at'
    )

    list_filter = ('restaurant', 'created_at')
    search_fields = ('customer__username', 'restaurant__restaurant_name')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [CartItemInline]


# ==========================================
# CART ITEM ADMIN
# ==========================================

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'cart',
        'menu_item',
        'quantity',
        'unit_price',
        'added_at'
    )

    list_filter = ('added_at',)
    search_fields = ('menu_item__food_name', 'cart__customer__username')
    readonly_fields = ('added_at',)
