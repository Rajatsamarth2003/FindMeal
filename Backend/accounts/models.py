# AbstractUser: Django ka existing user system extend karta hai.
# Role: User ke 3 roles define karta hai.
# choices: User sirf defined roles select kar sakta hai.
# default: New user ka default role Customer hoga.
# email: Har user ka email unique hoga.
# __str__: Admin panel mein username aur role display karega.

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    class Role(models.TextChoices):
        SUPER_ADMIN = 'SUPER_ADMIN', 'Super Admin'
        RESTAURANT_ADMIN = 'RESTAURANT_ADMIN', 'Restaurant Admin'
        CUSTOMER = 'CUSTOMER', 'Customer'

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CUSTOMER
    )

    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.username} - {self.role}"
