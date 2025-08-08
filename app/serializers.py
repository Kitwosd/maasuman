from . models import Category, Slider, Product
from rest_framework import serializers
from app2.models import *



domain = "https://maasuman.com"

# Slider Serializer Class
class SliderSerializers(serializers.ModelSerializer):
    image = serializers.SerializerMethodField('get_image_url')

    class Meta:
        model = Slider
        fields =['image']

    def get_image_url(self, obj):
        return f'{domain}{obj.image.url}'

#product Serializer
class ProductSerializer(serializers.ModelSerializer):

    image = serializers.SerializerMethodField('get_image_url')

    class Meta:
        model = Product
        fields ='__all__'

    def get_image_url(self, obj):
        return f'{domain}{obj.image.url}'
        

#category  with product
class CategorySerializer(serializers.ModelSerializer):
    products = ProductSerializer(many=True, read_only=True)  # Use many=True for a list of products
    class Meta:
        model = Category
        fields = '__all__'

class ContactDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactDetail
        fields = '__all__'


#category with product 
class ProductsSerializerDetail(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields =['product_id','product_name','image','current_price','previous_price','wholesaler','short_discriptions','ordering']

class CategoryWithProductSerializer(serializers.ModelSerializer):
    products = ProductsSerializerDetail(many=True, read_only=True, source='category')
    class Meta:
        model = Category
        fields = ['category_id','categories_name','image','order_number','products']
