from django import forms
from .models import Category, Dish, Comment
from django.conf import settings

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control rounded-pill shadow-sm",
                "placeholder": "Введіть назву категорії"
            }),
        }

from django import forms
from .models import Dish

class DishForm(forms.ModelForm):
    class Meta:
        model = Dish
        fields = ["name", "type", "file", "price", "description", "category"]
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control form-control-sm rounded-pill shadow-sm",
                "placeholder": "Введіть назву страви"
            }),
            "type": forms.Select(attrs={
                "class": "form-select form-select-sm shadow-sm"
            }),
            "file": forms.ClearableFileInput(attrs={
                "class": "form-control form-control-sm shadow-sm"
            }),
            "price": forms.NumberInput(attrs={
                "class": "form-control form-control-sm rounded-pill shadow-sm",
                "placeholder": "Ціна у грн"
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control form-control-sm shadow-sm",
                "rows": 3,
                "placeholder": "Короткий опис страви"
            }),
            "category": forms.Select(attrs={
                "class": "form-select form-select-sm shadow-sm"
            }),
        }



class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Напиши коментар...'}),
        }