from django import forms
from .models import PaymentMetod

class PaymentMetodForm(forms.ModelForm):
    class Meta:
        model = PaymentMetod
        fields = ['payment_method_name', 'qr_code']
        widgets = {
            'payment_method_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter payment method name'}),
            'qr_code': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
        }
