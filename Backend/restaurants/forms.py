
from django import forms
from .models import Restaurant


class RestaurantForm(forms.ModelForm):

    class Meta:
        model = Restaurant

        fields = [
            'restaurant_name',
            'city',
            'address',
            'phone',
            'description',
        ]

        widgets = {
            'restaurant_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter restaurant name'
            }),

            'city': forms.Select(attrs={
                'class': 'form-select'
            }),

            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter complete address'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter contact number'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe your restaurant'
            }),
        }
