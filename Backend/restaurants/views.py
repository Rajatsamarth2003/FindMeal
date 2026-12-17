
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import RestaurantForm
from .models import Restaurant

from django.db.models import Sum
from menus.models import Category, MenuItem
from discovery.models import Order


# ==========================================
# RESTAURANT ADMIN DASHBOARD
# ==========================================

@login_required
def restaurant_dashboard(request):

    if request.user.role != 'RESTAURANT_ADMIN':
        return redirect('user_login')

    restaurants = Restaurant.objects.filter(
        owner=request.user
    ).order_by('-created_at')

    # Dashboard Statistics
    total_food_items = MenuItem.objects.filter(
        category__restaurant__owner=request.user
    ).count()

    total_categories = Category.objects.filter(
        restaurant__owner=request.user
    ).count()

    confirmed_orders = Order.objects.filter(
        restaurant__owner=request.user,
        status=Order.OrderStatus.CONFIRMED
    )

    total_orders = confirmed_orders.count()

    total_revenue = confirmed_orders.aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    context = {
        'restaurants': restaurants,
        'total_food_items': total_food_items,
        'total_categories': total_categories,
        'total_orders': total_orders,
        'total_revenue': total_revenue,
    }

    return render(
        request,
        'restaurants/restaurant_dashboard.html',
        context
    )


# ==========================================
# RESTAURANT PROFILE
# ==========================================

@login_required
def restaurant_profile(request):

    if request.user.role != 'RESTAURANT_ADMIN':
        return redirect('user_login')

    # Get the restaurant owned by the logged-in admin
    restaurant = Restaurant.objects.filter(
        owner=request.user
    ).order_by('-created_at').first()

    if request.method == 'POST':

        form = RestaurantForm(
            request.POST,
            instance=restaurant
        )

        if form.is_valid():

            restaurant = form.save(commit=False)

            # Assign owner and pending status only for new profiles
            if restaurant.pk is None:
                restaurant.owner = request.user
                restaurant.approval_status = 'PENDING'

            restaurant.save()

            messages.success(
                request,
                'Restaurant profile saved successfully!'
            )

            return redirect('restaurant_dashboard')

        else:
            messages.error(
                request,
                'Please correct the errors in the form.'
            )

    else:

        form = RestaurantForm(instance=restaurant)

    return render(
        request,
        'restaurants/restaurant_profile.html',
        {'form': form}
    )



# ==========================================
# RESTAURANT ADMIN SETTINGS
# ==========================================

@login_required
def restaurant_settings(request):

    if request.user.role != 'RESTAURANT_ADMIN':
        return redirect('user_login')

    restaurant = Restaurant.objects.filter(
        owner=request.user
    ).order_by('-created_at').first()

    return render(
        request,
        'restaurants/restaurant_settings.html',
        {
            'restaurant': restaurant
        }
    )
