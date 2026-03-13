# contacts/forms.py
from django import forms
from .models import Contact_model
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class Contact_modelForm(forms.ModelForm):
    """
    Form to create or update a contact
    """
    class Meta:
        model = Contact_model
        fields = ['name', 'email', 'phone', 'address']

        # Add widgets for better UI (Tailwind ready)
        widgets = {
            'name': forms.TextInput(attrs={'class': 'border rounded p-2 w-full', 'placeholder': 'Full Name'}),
            'email': forms.EmailInput(attrs={'class': 'border rounded p-2 w-full', 'placeholder': 'Email Address'}),
            'phone': forms.TextInput(attrs={'class': 'border rounded p-2 w-full', 'placeholder': 'Phone Number'}),
            'address': forms.Textarea(attrs={'class': 'border rounded p-2 w-full', 'placeholder': 'Address', 'rows':3}),
        }

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'placeholder':'Email'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']