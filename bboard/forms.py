from django.forms import ModelForm
from .models import Bb
from django import forms

class BbForm(ModelForm):
    class Meta:
        model = Bb
        fields = ('title', 'content', 'price', 'rubric')
        widgets = {
            'tags': forms.CheckboxSelectMultiple(),  # или SelectMultiple
        }