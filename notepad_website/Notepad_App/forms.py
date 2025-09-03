from django.forms import ModelForm
from django import forms
from .models import *

class CreateNote(ModelForm):
    class Meta:
        model= Note
        exclude = ['user']
        fields = "__all__"
        widgets = {'description': forms.Textarea(attrs={'rows': 6, 'cols':50}), 'topic':forms.Textarea(attrs={'rows':2,'cols':50})}
 