# Super Admin categories add kar sakega.
# Categories edit aur delete kar sakega.
# Restaurant ke according filter kar sakega.
# Active/Inactive status manage kar sakega.
from django.contrib import admin
from .models import Category, MenuItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'category_name',
        'restaurant',
        'is_active',
        'created_at',
    )

    list_filter = (
        'is_active',
        'restaurant',
    )

    search_fields = (
        'category_name',
        'restaurant__restaurant_name',
    )

    list_editable = ('is_active',)

    ordering = ('category_name',)

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'food_name',
        'category',
        'price',
        'is_available',
        'created_at',
    )

    list_filter = (
        'is_available',
        'category',
        'food_type',
    )

    search_fields = (
        'food_name',
        'description',
        'category__category_name',
    )

    list_editable = ('is_available',)

    ordering = ('food_name',)
