
from django.db import models
from restaurants.models import Restaurant


# ==========================================
# CATEGORY MODEL
# ==========================================

class Category(models.Model):

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='categories'
    )

    category_name = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'categories'
        ordering = ['category_name']

        constraints = [
            models.UniqueConstraint(
                fields=['restaurant', 'category_name'],
                name='unique_category_per_restaurant'
            )
        ]

    def __str__(self):
        return self.category_name

# ==========================================
# MENU ITEM MODEL
# ==========================================

class MenuItem(models.Model):

    class FoodType(models.TextChoices):
        VEG = 'VEG', 'Vegetarian'
        NON_VEG = 'NON_VEG', 'Non-Vegetarian'
        OTHER = 'OTHER', 'Other'

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='menu_items'
    )

    food_name = models.CharField(max_length=150)

    description = models.TextField(blank=True)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    food_image = models.ImageField(
        upload_to='menu_items/',
        blank=True,
        null=True
    )

    food_type = models.CharField(
        max_length=10,
        choices=FoodType.choices,
        default=FoodType.VEG
    )

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'menu_items'
        ordering = ['food_name']

        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gte=0),
                name='menu_item_price_non_negative'
            )
        ]

    def __str__(self):
        return f"{self.food_name} - {self.category.category_name}"