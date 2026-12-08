
from django import forms
from .models import Category, MenuItem


class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category

        fields = [
            'category_name',
            'description',
            'is_active',
        ]

        widgets = {
            'category_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter category name'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter category description'
            }),

            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }


# ==========================================
# MENU ITEM FORM
# ==========================================

class MenuItemForm(forms.ModelForm):

    class Meta:
        model = MenuItem

        fields = [
            'category',
            'food_name',
            'description',
            'price',
            'food_image',
            'food_type',
            'is_available',
        ]

        widgets = {
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),

            'food_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter food name'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter food description'
            }),

            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter food price',
                'min': '0',
                'step': '0.01'
            }),

            'food_image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'food_type': forms.Select(attrs={
                'class': 'form-select'
            }),

            'is_available': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }