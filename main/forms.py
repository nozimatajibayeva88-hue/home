from django import forms
from django.core.validators import ValidationError
from .models import Category, Announcement, Comment

class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        exclude = ['views']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control'


            }),
            'color': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 1



            }),
            'price':forms.NumberInput(attrs={
                'class': 'form-control',


            }),
            'made_in': forms.Textarea(attrs={
                'class': 'form-control',
                'rows':2
            }),
            'info': forms.Textarea(attrs={
                'class': 'form-control',
                'rows':10,

            }),
            'product_in': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'brand':forms.Select(attrs={
                'class': 'form-select'

            }),
            'update_at': forms.Select(attrs={
                'class': 'form-select'
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
            })
        }



class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = "__all__"

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)

        def clean_price(self):
            price = self.cleaned_data.get('price')
            if price <= 0:
                raise ValidationError
            return price
