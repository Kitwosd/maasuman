from django.urls import path, include
from rest_framework.routers import SimpleRouter
from . import views
from . views import CartItemViews,CartItemsDeleteUpdate, WhichListAPIView


urlpatterns = [ 
    path('', CartItemViews.as_view()),
    path('delete/<uuid:cart_id>', CartItemViews.as_view(),name='cart_delete'),
    path('update/<uuid:cart_item_id>',CartItemsDeleteUpdate.as_view(), name='cart_item_update'),
    path('item/delete/<uuid:cart_item_id>',CartItemsDeleteUpdate.as_view(), name='cart_item_delete'),
    # path('delete/<int:id>',CartItemsDeleteUpdate.as_view(), name='cartitemdelete'),
    path('whichlist', WhichListAPIView.as_view(), name='whichList'),
    path('whichlist/<int:id>', WhichListAPIView.as_view(), name='whichList')
]