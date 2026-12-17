
from django.contrib import admin
from .models import City, Restaurant, RestaurantImage


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ('city_name', 'state')
    search_fields = ('city_name', 'state')


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = (
        'restaurant_name',
        'owner',
        'city',
        'approval_status',
        'created_at',
    )
    list_filter = ('approval_status', 'city')
    search_fields = ('restaurant_name', 'owner__username')


@admin.register(RestaurantImage)
class RestaurantImageAdmin(admin.ModelAdmin):
    list_display = (
        'restaurant',
        'caption',
        'created_at',
    )
    search_fields = ('restaurant__restaurant_name', 'caption')
