
from django.db import models
from django.conf import settings


# ==========================================
# 1. CITY MODEL
# ==========================================

class City(models.Model):

    city_name = models.CharField(max_length=100)
    state = models.CharField(max_length=100)

    class Meta:
        db_table = 'cities'
        ordering = ['city_name']
        constraints = [
            models.UniqueConstraint(
                fields=['city_name', 'state'],
                name='unique_city_state'
            )
        ]

    def __str__(self):
        return f"{self.city_name}, {self.state}"


# ==========================================
# 2. RESTAURANT MODEL
# ==========================================

class Restaurant(models.Model):

    class ApprovalStatus(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        APPROVED = 'APPROVED', 'Approved'
        REJECTED = 'REJECTED', 'Rejected'

    # Restaurant Admin
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='restaurants'
    )

    # Restaurant City
    city = models.ForeignKey(
        City,
        on_delete=models.PROTECT,
        related_name='restaurants'
    )

    # Restaurant Information
    restaurant_name = models.CharField(max_length=200)

    address = models.TextField()

    phone = models.CharField(max_length=15)

    description = models.TextField(blank=True)

    # Admin Approval
    approval_status = models.CharField(
        max_length=20,
        choices=ApprovalStatus.choices,
        default=ApprovalStatus.PENDING
    )

    rejection_reason = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'restaurants'
        ordering = ['-created_at']

    def __str__(self):
        return self.restaurant_name




# 3. RESTAURANT IMAGE MODEL

class RestaurantImage(models.Model):

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='restaurant_images/'
    )

    caption = models.CharField(
        max_length=200,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        db_table = 'restaurant_images'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.restaurant.restaurant_name} - Image {self.id}"
