
from django.urls import path
from . import views

urlpatterns = [

    path(
        'dashboard/',
        views.restaurant_dashboard,
        name='restaurant_dashboard'
    ),

    path(
        'profile/',
        views.restaurant_profile,
        name='restaurant_profile'
    ),

]
