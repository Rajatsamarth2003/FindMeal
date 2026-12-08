
import json

from decimal import Decimal, InvalidOperation

from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db import transaction
from django.db.models import Prefetch

from restaurants.models import Restaurant, City
from menus.models import Category, MenuItem
from .models import Order, OrderItem


@login_required
def customer_dashboard(request):
    return render(request, 'discovery/customer_dashboard.html')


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


@login_required
def restaurant_menu(request, restaurant_id):

    restaurant = get_object_or_404(
        Restaurant,
        id=restaurant_id,
        approval_status=Restaurant.ApprovalStatus.APPROVED
    )

    # ----------------------------------
    # SAVE ORDER - POST REQUEST
    # ----------------------------------

    if request.method == 'POST':

        try:
            data = json.loads(request.body)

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

            # Do not allow confirmation above the budget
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

    # ----------------------------------
    # DISPLAY RESTAURANT MENU - GET
    # ----------------------------------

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


