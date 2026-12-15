
from django import forms
from .models import User


class AccountDetailsForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['first_name', 'email', 'username']

        labels = {
            'first_name': 'Full Name',
            'email': 'Email Address',
            'username': 'Username',
        }

        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email address'
            }),
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your username'
            }),
        }

    def clean_email(self):
        email = self.cleaned_data['email'].strip()

        if User.objects.filter(email__iexact=email).exclude(
            pk=self.instance.pk
        ).exists():
            raise forms.ValidationError(
                'This email address is already registered.'
            )

        return email

    def clean_username(self):
        username = self.cleaned_data['username'].strip()

        if User.objects.filter(username__iexact=username).exclude(
            pk=self.instance.pk
        ).exists():
            raise forms.ValidationError(
                'This username is already taken.'
            )

        return username
