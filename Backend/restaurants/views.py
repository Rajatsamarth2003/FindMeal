
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import RestaurantForm
from .models import Restaurant


# ==========================================
# RESTAURANT ADMIN DASHBOARD
# ==========================================

@login_required
def restaurant_dashboard(request):

    if request.user.role != 'RESTAURANT_ADMIN':
        return redirect('user_login')

    # Get restaurants belonging to logged-in admin
    restaurants = Restaurant.objects.filter(
        owner=request.user
    ).order_by('-created_at')

    return render(
        request,
        'restaurants/restaurant_dashboard.html',
        {'restaurants': restaurants}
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
