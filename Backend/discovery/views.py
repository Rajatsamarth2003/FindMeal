
import json

from decimal import Decimal, InvalidOperation

from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db import transaction
from django.db.models import Prefetch

from restaurants.models import Restaurant, City
from menus.models import Category, MenuItem
from .models import Order, OrderItem, Cart, CartItem


# ==========================================
# CUSTOMER DASHBOARD
# ==========================================

@login_required
def customer_dashboard(request):
    return render(request, 'discovery/customer_dashboard.html')


# ==========================================
# RESTAURANT LIST
# ==========================================

@login_required
def restaurant_list(request):

    cities = City.objects.all()

    selected_city = request.GET.get('city')
    budget_value = request.GET.get('budget', '').strip()

    restaurants = Restaurant.objects.filter(
        approval_status=Restaurant.ApprovalStatus.APPROVED
    ).select_related('city')

    # City Filter
    if selected_city:
        restaurants = restaurants.filter(city_id=selected_city)

    budget_error = ''

    # Budget Filter
    if budget_value:

        try:
            budget = Decimal(budget_value)

            if not budget.is_finite() or budget < 0:
                raise InvalidOperation

            restaurants = restaurants.filter(
                categories__is_active=True,
                categories__menu_items__is_available=True,
                categories__menu_items__price__lte=budget
            ).distinct()

        except InvalidOperation:
            budget_error = 'Please enter a valid budget.'
            restaurants = Restaurant.objects.none()

    context = {
        'restaurants': restaurants,
        'cities': cities,
        'selected_city': selected_city,
        'budget_value': budget_value,
        'budget_error': budget_error,
    }

    return render(
        request,
        'discovery/restaurant_list.html',
        context
    )


# ==========================================
# RESTAURANT MENU AND ORDER CONFIRMATION
# ==========================================

@login_required
def restaurant_menu(request, restaurant_id):

    restaurant = get_object_or_404(
        Restaurant,
        id=restaurant_id,
        approval_status=Restaurant.ApprovalStatus.APPROVED
    )

    # SAVE ORDER - POST REQUEST

    if request.method == 'POST':

        try:
            data = json.loads(request.body)

            if not isinstance(data, dict):
                raise ValueError

            budget = Decimal(str(data.get('budget', '')))

            if not budget.is_finite() or budget < 0:
                return JsonResponse({
                    'success': False,
                    'message': 'Please enter a valid budget.'
                }, status=400)

            items = data.get('items', [])

            if not isinstance(items, list) or not items:
                return JsonResponse({
                    'success': False,
                    'message': 'Please select at least one food item.'
                }, status=400)

            # Validate item IDs and quantities
            requested_quantities = {}

            for entry in items:

                if not isinstance(entry, dict):
                    return JsonResponse({
                        'success': False,
                        'message': 'Invalid order item.'
                    }, status=400)

                item_id = int(entry.get('item_id'))
                quantity = int(entry.get('quantity'))

                if item_id <= 0 or quantity <= 0 or quantity > 1000:
                    return JsonResponse({
                        'success': False,
                        'message': 'Invalid food item quantity.'
                    }, status=400)

                requested_quantities[item_id] = (
                    requested_quantities.get(item_id, 0) + quantity
                )

                if requested_quantities[item_id] > 1000:
                    return JsonResponse({
                        'success': False,
                        'message': 'Maximum quantity limit exceeded.'
                    }, status=400)

            # Get actual available menu items from database
            menu_items = MenuItem.objects.filter(
                id__in=requested_quantities.keys(),
                category__restaurant=restaurant,
                category__is_active=True,
                is_available=True
            )

            if menu_items.count() != len(requested_quantities):
                return JsonResponse({
                    'success': False,
                    'message': 'One or more selected food items are unavailable.'
                }, status=400)

            # Calculate total using database prices
            total_amount = Decimal('0.00')

            for menu_item in menu_items:

                quantity = requested_quantities[menu_item.id]

                total_amount += menu_item.price * quantity

            # Budget validation
            if total_amount > budget:
                return JsonResponse({
                    'success': False,
                    'message': 'Your order exceeds your budget. Please update your selection.'
                }, status=400)

            # Save order and its items together
            with transaction.atomic():

                order = Order.objects.create(
                    customer=request.user,
                    restaurant=restaurant,
                    budget_amount=budget,
                    total_amount=total_amount
                )

                for menu_item in menu_items:

                    quantity = requested_quantities[menu_item.id]

                    OrderItem.objects.create(
                        order=order,
                        menu_item=menu_item,
                        food_name=menu_item.food_name,
                        quantity=quantity,
                        unit_price=menu_item.price,
                        subtotal=menu_item.price * quantity
                    )

            return JsonResponse({
                'success': True,
                'message': 'Your order has been confirmed successfully!',
                'order_id': order.id,
                'total_amount': str(total_amount)
            })

        except (json.JSONDecodeError, TypeError, ValueError, InvalidOperation):
            return JsonResponse({
                'success': False,
                'message': 'Invalid order information.'
            }, status=400)

    # DISPLAY RESTAURANT MENU - GET

    categories = Category.objects.filter(
        restaurant=restaurant,
        is_active=True
    ).prefetch_related(
        Prefetch(
            'menu_items',
            queryset=MenuItem.objects.filter(is_available=True)
        )
    )

    budget_value = request.GET.get('budget', '').strip()

    context = {
        'restaurant': restaurant,
        'categories': categories,
        'budget_value': budget_value,
    }

    return render(
        request,
        'discovery/restaurant_menu.html',
        context
    )


# ==========================================
# ADD TO CART
# ==========================================

@login_required
def add_to_cart(request, restaurant_id):

    if request.method != 'POST':
        return JsonResponse({
            'success': False,
            'message': 'Invalid request method.'
        }, status=405)

    restaurant = get_object_or_404(
        Restaurant,
        id=restaurant_id,
        approval_status=Restaurant.ApprovalStatus.APPROVED
    )

    try:
        data = json.loads(request.body)

        if not isinstance(data, dict):
            raise ValueError

        item_id = int(data.get('item_id'))
        quantity = int(data.get('quantity', 1))

        if item_id <= 0 or quantity <= 0 or quantity > 1000:
            return JsonResponse({
                'success': False,
                'message': 'Invalid food item or quantity.'
            }, status=400)

        # Verify food item belongs to selected restaurant
        menu_item = get_object_or_404(
            MenuItem,
            id=item_id,
            category__restaurant=restaurant,
            category__is_active=True,
            is_available=True
        )

        with transaction.atomic():

            # Get existing restaurant cart or create new cart
            cart, created = Cart.objects.get_or_create(
                customer=request.user,
                restaurant=restaurant
            )

            # Check whether item already exists in cart
            cart_item = CartItem.objects.filter(
                cart=cart,
                menu_item=menu_item
            ).first()

            if cart_item:

                new_quantity = cart_item.quantity + quantity

                if new_quantity > 1000:
                    return JsonResponse({
                        'success': False,
                        'message': 'Maximum quantity limit exceeded.'
                    }, status=400)

                cart_item.quantity = new_quantity

                cart_item.save(update_fields=['quantity'])

            else:

                cart_item = CartItem.objects.create(
                    cart=cart,
                    menu_item=menu_item,
                    quantity=quantity,
                    unit_price=menu_item.price
                )

            cart.save(update_fields=['updated_at'])

        return JsonResponse({
            'success': True,
            'message': 'Food item added to cart successfully!',
            'cart_id': cart.id,
            'cart_item_id': cart_item.id,
            'quantity': cart_item.quantity
        })

    except (json.JSONDecodeError, TypeError, ValueError):
        return JsonResponse({
            'success': False,
            'message': 'Invalid cart information.'
        }, status=400)


    
@login_required
def cart_detail(request):

    carts = Cart.objects.filter(
        customer=request.user
    ).select_related(
        'restaurant'
    ).prefetch_related(
        'items__menu_item'
    ).order_by('-updated_at')

    cart_data = []

    for cart in carts:

        items = cart.items.all()

        total_amount = sum(
            (item.unit_price * item.quantity for item in items),
            Decimal('0.00')
        )

        cart_data.append({
            'cart': cart,
            'items': items,
            'total_amount': total_amount
        })

    context = {
        'cart_data': cart_data
    }

    return render(
        request,
        'discovery/cart_detail.html',
        context
    )



@login_required
def update_cart_item(request, item_id):

    if request.method != 'POST':
        return JsonResponse({
            'success': False,
            'message': 'Invalid request method.'
        }, status=405)

    try:
        data = json.loads(request.body)
        quantity = int(data.get('quantity'))

        if quantity < 1 or quantity > 1000:
            return JsonResponse({
                'success': False,
                'message': 'Quantity must be between 1 and 1000.'
            }, status=400)

        cart_item = get_object_or_404(
            CartItem,
            id=item_id,
            cart__customer=request.user
        )

        cart_item.quantity = quantity
        cart_item.save(update_fields=['quantity'])

        subtotal = cart_item.unit_price * quantity

        return JsonResponse({
            'success': True,
            'message': 'Cart quantity updated successfully!',
            'quantity': quantity,
            'subtotal': str(subtotal)
        })

    except (json.JSONDecodeError, TypeError, ValueError):
        return JsonResponse({
            'success': False,
            'message': 'Invalid quantity information.'
        }, status=400)




@login_required
def remove_cart_item(request, item_id):

    if request.method != 'POST':
        return JsonResponse({
            'success': False,
            'message': 'Invalid request method.'
        }, status=405)

    cart_item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__customer=request.user
    )

    cart_item.delete()

    return JsonResponse({
        'success': True,
        'message': 'Food item removed from cart successfully!'
    })




# ==========================================
# CUSTOMER ORDER HISTORY
# ==========================================

@login_required
def customer_order_history(request):

    orders = Order.objects.filter(
        customer=request.user
    ).select_related(
        'restaurant'
    ).prefetch_related(
        'items'
    ).order_by('-created_at')

    context = {
        'orders': orders
    }

    return render(
        request,
        'discovery/customer_order_history.html',
        context
    )


# ==========================================
# CUSTOMER ORDER DETAIL
# ==========================================

@login_required
def customer_order_detail(request, order_id):

    order = get_object_or_404(
        Order.objects.select_related(
            'restaurant'
        ).prefetch_related(
            'items'
        ),
        id=order_id,
        customer=request.user
    )

    context = {
        'order': order
    }

    return render(
        request,
        'discovery/customer_order_detail.html',
        context
    )


# ==========================================
# CANCEL CUSTOMER ORDER
# ==========================================

@login_required
def cancel_customer_order(request, order_id):

    if request.method != 'POST':
        return JsonResponse(
            {'success': False, 'message': 'Invalid request method.'},
            status=405
        )

    order = get_object_or_404(
        Order,
        id=order_id,
        customer=request.user
    )

    if order.status != Order.OrderStatus.CONFIRMED:
        return JsonResponse(
            {
                'success': False,
                'message': 'This order cannot be cancelled.'
            },
            status=400
        )

    order.status = Order.OrderStatus.CANCELLED
    order.save(update_fields=['status'])

    return JsonResponse({
        'success': True,
        'message': 'Your order has been cancelled successfully!'
    })
