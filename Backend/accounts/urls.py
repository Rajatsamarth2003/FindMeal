
from django.urls import path
from . import views

urlpatterns = [
    # Customer Registration
    path(
        'register/',
        views.customer_register,
        name='customer_register'
    ),

    # Restaurant Admin Registration
    path(
        'restaurant-register/',
        views.restaurant_admin_register,
        name='restaurant_admin_register'
    ),

    # Login
    path(
        'login/',
        views.user_login,
        name='user_login'
    ),

    # Logout
    path(
        'logout/',
        views.user_logout,
        name='user_logout'
    ),

    # Change Password
    path(
        'change-password/',
        views.change_password,
        name='change_password'
    ),

    # Update Account Details
    path(
    'update-account/',
    views.update_account_details,
    name='update_account_details'
    ),


]
