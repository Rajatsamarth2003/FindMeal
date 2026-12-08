
from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.customer_dashboard, name='customer_dashboard'),

    path('restaurants/', views.restaurant_list, name='restaurant_list'),

    path(
        'restaurants/<int:restaurant_id>/menu/',
        views.restaurant_menu,
        name='restaurant_menu'
    ),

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
