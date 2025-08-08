from django.contrib import admin

from .models import Order, OrderItem,OrderPaymentSlip,DeliveryAgent,ShippingDetails,UserHome,PaymentMetod

admin.site.register(PaymentMetod)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
   
   
class OrderPaymentSlipAdmin(admin.TabularInline):
    model = OrderPaymentSlip
    max_num =1

class ShippingDetailsAdmin(admin.TabularInline):
    model =ShippingDetails


class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderItemInline,OrderPaymentSlipAdmin,ShippingDetailsAdmin]
    list_filter = ['payment_method', 'order_status']
    
admin.site.register(Order, OrderAdmin)


class DeliveryAgentAdmin(admin.ModelAdmin):
    model = DeliveryAgent
    list_display =['id','name','address','email','phone']
admin.site.register(DeliveryAgent, DeliveryAgentAdmin)

class UserHomeAdmin(admin.ModelAdmin):
    model= UserHome
    list_display = ['user','id','location','phoneNo']
admin.site.register(UserHome, UserHomeAdmin)