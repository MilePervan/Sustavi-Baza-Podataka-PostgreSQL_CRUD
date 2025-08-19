from django import forms
from .models import apartman

class ApartmanForm(forms.ModelForm):
    class Meta:
        model = apartman
        fields = '__all__'  # You can also specify the fields explicitly if needed
