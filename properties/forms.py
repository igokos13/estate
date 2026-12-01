from django import forms
from .models import Property


class PropertyFilterForm(forms.ModelForm):
    q = forms.CharField(label="Название", required=False, max_length=100)
    city = forms.CharField(label="Город", required=False, max_length=100)
    deal_type = forms.ChoiceField(
        label ='Тип сделки', required=False,
        choices= [('', 'Любая')] + Property.DEAL_TYPE_CHOICES
    )