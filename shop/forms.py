from django import forms
from .models import Category, Product, Review

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['category', 'title', 'price', 'description']


class ReviewForm(forms.ModelForm): 
    class Meta:
        model = Review
        fields = ['author', 'rating']