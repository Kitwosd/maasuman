from django.urls import path, include

from rest_framework.routers import SimpleRouter
from . import views
from .views import (
                    PlaceOrder,
                    OrderDeleteUpdateView,
                    OrderCreateView,
                    OrderDeleteUpdateView,
                    ShippindDetails,
                    PaymentMethodViews,
                    OrderPaymentSlipView
                    )




urlpatterns = [ 
    path('', OrderCreateView.as_view(), name="orderlist"),
    path('single/order/<int:id>', OrderDeleteUpdateView.as_view(), name="orderdelet"),
    path('place-order', PlaceOrder.as_view(), name = 'place_order'),
    path('shipping/details', ShippindDetails.as_view(), name='shippin_details'),
    path('shipping/details/<int:id>', ShippindDetails.as_view(), name='shippin_delete_details'),
    path('payment/methods',PaymentMethodViews.as_view(), name='paymentmethods'),
    path('payment/slip',OrderPaymentSlipView.as_view(), name='payment_slip')

]