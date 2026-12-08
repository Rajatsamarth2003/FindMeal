
from django.contrib import admin
from .models import City, Restaurant


@admin.register(City)
class CityAdmin(admin.ModelAdmin):

    list_display = ('id', 'city_name', 'state')

    search_fields = ('city_name', 'state')

    ordering = ('city_name',)



@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'restaurant_name',
        'owner',
        'city',
        'phone',
        'approval_status',
        'created_at',
    )

    list_filter = (
        'approval_status',
        'city',
    )

    list_editable = ('approval_status',)

    search_fields = (
        'restaurant_name',
        'owner__username',
        'phone',
    )

    readonly_fields = ('created_at',)

    ordering = ('-created_at',)
