
from django.contrib import admin
from .models import RegistrationFee, Payment


@admin.register(RegistrationFee)
class RegistrationFeeAdmin(admin.ModelAdmin):

    list_display = (
        'amount',
        'is_active',
        'updated_at',
    )

    list_filter = ('is_active',)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'user',
        'restaurant',
        'amount',
        'payment_gateway',
        'payment_status',
        'created_at',
    )

    list_filter = (
        'payment_status',
        'payment_gateway',
        'created_at',
    )

    search_fields = (
        'user__username',
        'restaurant__restaurant_name',
        'payment_id',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )
