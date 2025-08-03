from django import forms
from .models import Orders,Ratings

class OrderForm(forms.ModelForm):
    class Meta:
        model = Orders
        fields = ('prodqty', 'location',)

class RatingForm(forms.ModelForm):
    class Meta:
        model = Ratings
        fields = ('rpcost','rpquality','rsflexibitilty','rstrust','rstimedelivery',)