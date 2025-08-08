from django import forms
from app.models import *
from cart.models import *
from .models import *
from orders.models import *
from account.models import *
from ckeditor.fields import RichTextField
# from ckeditor.widgets import CKEditorWidget
# from ckeditor_uploader.widgets import CKEditorUploadingWidget

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'

  
class SliderForm(forms.ModelForm):
    class Meta:
        model = Slider
        fields = '__all__'


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'



        

class DeliveryAgentForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['name','phone_No','email','password']
        
        
class WholesellerForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['name','phone_No','email','password']
        
        
class WholesellerDataForm(forms.ModelForm):
    class Meta:
        model = WholesellerData
        fields = ['address', 'business', 'national_id_image']

    # def clean(self):
    #     cleaned_data = super().clean()
    #     user = cleaned_data.get('user')

    #     if not user or not user.is_wholeseller:
    #         raise forms.ValidationError('Invalid user for wholeseller data.')

    #     return cleaned_data

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = '__all__'


class OrderItemForm(forms.ModelForm):
    class Meta:
        model = OrderItem
        fields = '__all__'



class ShippingDetailsForm(forms.ModelForm):
    class Meta:
        model = ShippingDetails
        fields = '__all__'

class CustomerOrderForm(forms.ModelForm):
    class Meta:
        model = CustomerOrder
        fields = '__all__'


class UserHomeForm(forms.ModelForm):
    class Meta:
        model = UserHome     
        fields = '__all__'
        
        
class CartItemForm(forms.ModelForm):
    class Meta:
        model = CartItem
        fields = '__all__'



class WishListForm(forms.ModelForm):
    class Meta:
        model = WishList
        fields = '__all__'





class ContactDetailForm(forms.ModelForm):
    class Meta:
        model = ContactDetail
        fields = '__all__'



