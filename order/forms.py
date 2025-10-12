from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['name', 'phone', 'address', 'payment_method']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ваше ім’я'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ваш телефон'}),
            'address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Адреса доставки'}),
            'payment_method': forms.Select(attrs={'class': 'form-select'}),
        }
