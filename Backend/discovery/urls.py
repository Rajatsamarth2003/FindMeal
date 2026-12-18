
from django.urls import path
from . import views

urlpatterns = [

    # Customer Dashboard
    path(
        'dashboard/',
        views.customer_dashboard,
        name='customer_dashboard'
    ),

    # Restaurant Listing
    path(
        'restaurants/',
        views.restaurant_list,
        name='restaurant_list'
    ),

    # Restaurant Menu
    path(
        'restaurants/<int:restaurant_id>/menu/',
        views.restaurant_menu,
        name='restaurant_menu'
    ),

    path(
        'restaurants/<int:restaurant_id>/add-to-cart/',
        views.add_to_cart,
        name='add_to_cart'
    ),
    # Cart Details
    path(
        'cart/',
        views.cart_detail,
        name='cart_detail'
    ),


    #Update cart Item
    path(
        'cart/update/<int:item_id>/',
        views.update_cart_item,
        name='update_cart_item'
    ),

    # Remove Cart Item
    path(
        'cart/remove/<int:item_id>/',
        views.remove_cart_item,
        name='remove_cart_item'
    ),


    # Customer Orders
    path(
        'orders/',
        views.customer_order_history,
        name='customer_order_history'
    ),

    path(
        'orders/<int:order_id>/',
        views.customer_order_detail,
        name='customer_order_detail'
    ),

    path(
        'orders/<int:order_id>/cancel/',
        views.cancel_customer_order,
        name='cancel_customer_order'
    ),

]
