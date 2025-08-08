from rest_framework import serializers
from app.models import Product
from account.models import User
from app.serializers import ProductSerializer
from .models import Order, OrderPaymentSlip,OrderItem,CustomerOrder,ShippingDetails, UserHome, PaymentMetod
from cart.models import Cart



domain = "https://maasuman.com"


class PaymentMethodSerializer(serializers.ModelSerializer):
    class Meta:
        model  = PaymentMetod
        fields ='__all__'


#payment slip 
class OrderPaymentSlipSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderPaymentSlip
        fields ='__all__'


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model= User
        fields= ['id','name','email']


class OrderItemSerializer(serializers.ModelSerializer):
    #product = ProductSerializer( read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'order', 'product', 'quantity', 'get_cost']



class ShippingDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShippingDetails
        fields =['id','fullname','location','landmark','phoneNumber','alternativeNo']



class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    shipping_details = ShippingDetailsSerializer()
    payment_slip = OrderPaymentSlipSerializer(read_only=True)  # Include payment_slip field

    class Meta:
        model = Order
        fields = ['id', 'payment_method', 'order_status', 'shippingPrice', 'taxPrice',
                  'totalPrice', 'get_total_cost', 'created', 'updated', 'items',
                  'shipping_details', 'payment_slip']  

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        shipping_data = validated_data.pop('shipping_details')

        shippingDetails = self.context.get('shippingDetails')
        order = Order.objects.create(**validated_data)

        for item_data in items_data:
            OrderItem.objects.create(order=order, **item_data)

        user = self.context.get('user')
        try:
            cartId = Cart.objects.get(customer=user)
            cartId.delete()
        except:
            raise serializers.ValidationError({"msg": "no item in cart !"})

        ShippingDetails.objects.create(order=order,
                                        fullname=shippingDetails.fullName,
                                        location=shippingDetails.location,
                                        landmark=shippingDetails.landMark,
                                        phoneNumber=shippingDetails.phoneNo,
                                        alternativeNo=shippingDetails.altPhoneNo
                                        )

       
        return order

    
class OrderItems(serializers.ModelSerializer):
    product = ProductSerializer( read_only=True)
    

    class Meta:
        model = OrderItem
        fields = ['id', 'order', 'product', 'quantity','get_cost']


class UserOrderSerializer(serializers.ModelSerializer):
    items = OrderItems(many = True)
    user = UserSerializer()

    shipping_details = ShippingDetailsSerializer()

    payment_method = serializers.SlugRelatedField(
        queryset=PaymentMetod.objects.all(), slug_field="payment_method_name"
    )
    payment_slip = OrderPaymentSlipSerializer( read_only=True, source="orderPaymentslip")  

    
    class Meta:
        model = Order
        fields = ['id', 'user', 'payment_method',
                            'payment_slip', 
                            'order_status','itemsPrice',
                            'shippingPrice','taxPrice',
                            'totalPrice', 'get_total_cost',
                            'created', 'updated', 'items',
                            'shipping_details'
                            ]







#customer home 
class  UserHomeSerializer(serializers.ModelSerializer):
    user = serializers.SlugRelatedField(
        queryset=User.objects.all(), slug_field="name", required=False
    )
    
    class Meta:
        model= UserHome
        fields ='__all__'




#testing part
class CustomerOrderSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = CustomerOrder
        fields ='__all__'





