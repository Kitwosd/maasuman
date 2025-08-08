from django.urls import path
from .import views
from . views import *
from django.urls import re_path
from django.conf import settings
from django.views.static import serve
from django.conf.urls.static import static


app_name='app2'

urlpatterns = [
    path('', views.index, name='index'), # Meat Category List 
    path('login/', views.login, name='login'),
    path('logout', views.userlogout, name='logout'),
    path('privacy-policy/', views.privacy, name='privacy_policy'),


    path('change-password/', views.change_password, name='change_password'),

    path('add-product/', ProductView.as_view(), name='add_Product'),
    path('edit-product/<uuid:id>/', ProductView.as_view(), name='edit_Product'),
    path('product/', ProductListView.as_view(), name='Product'),
    path('product-delete/<uuid:id>/', ProductDeleteView.as_view(), name='Productdelete'),
    
    path('add-slider/', SliderView.as_view(), name='add_Slider'),
    path('edit-slider/<int:id>/', SliderView.as_view(), name='edit_Slider'),
    path('slider/', SliderListView.as_view(), name='Slider'),
    path('slider-delete/<int:id>/', SliderDeleteView.as_view(), name='Sliderdelete'),    
    
    path('add_delivery-agent/', DeliveryAgentView.as_view(), name='add_DeliveryAgent'),
    path('edit-delivery-agent/<int:id>/', DeliveryAgentView.as_view(), name='edit_DeliveryAgent'),
    path('delivery-agent/', DeliveryAgentListView.as_view(), name='DeliveryAgent'),
    path('delivery-agent-delete/<int:id>/', DeliveryAgentDeleteView.as_view(), name='DeliveryAgentdelete'),
    
    path('add_wholeseller/', WholesellerView.as_view(), name='add_Wholeseller'),
    path('edit-wholeseller/<int:id>/', WholesellerView.as_view(), name='edit_Wholeseller'),
    path('wholeseller/', WholesellerListView.as_view(), name='Wholeseller'),
    path('wholeseller-delete/<int:id>/', WholesellerDeleteView.as_view(), name='Wholesellerdelete'),
    path('user/', UserListView.as_view(), name='User'),
    path('User-delete/<int:id>/', UserDeleteView.as_view(), name='Userdelete'),
    path('add-category/', CategoryView.as_view(), name='add_Category'),
    path('edit-category/<uuid:id>/', CategoryView.as_view(), name='edit_Category'),
    path('category/', CategoryListView.as_view(), name='Category'),
    path('category-delete/<uuid:id>/', CategoryDeleteView.as_view(), name='Categorydelete'),
    
    
    path('active-order-list/', active_order_listListView.as_view(), name='active_order_list'),
    path('order-list/', order_listListView.as_view(), name='order_list'),
    
    path('update-order-list/<int:id>/', views.update_order_list, name='update_order_list'),
    path('update-active-order-list/<int:id>/', views.update_active_order_list, name='update_active_order_list'),
    path('order-list-delete/<int:id>/', order_listDeleteView.as_view(), name='order_listdelete'),
    
    path('active-delete-order-list/<int:id>/', activeorder_listDeleteView.as_view(), name='delete_active_order_list'),
    path('order-details/<int:id>/', views.OrderDetail, name='OrderDetail'),
   
    path('add-contact-detail/', ContactDetailView.as_view(), name='add_ContactDetail'),
    path('edit-contact-detail/<int:id>/', ContactDetailView.as_view(), name='edit_ContactDetail'),
    path('contact-detail/', ContactDetailListView.as_view(), name='ContactDetail'),
    path('contact-detail-delete/<int:id>/', ContactDetailDeleteView.as_view(), name='ContactDetaildelete'),
    path('invoice/<int:id>/',  views.invoice, name='invoice'),
    
    path('add-paymentMetod/', PaymentMetodView.as_view(), name='add_PaymentMetod'),
    path('edit-paymentMetod/<int:id>/', PaymentMetodView.as_view(), name='edit_PaymentMetod'),
    path('paymentMetod/', PaymentMetodListView.as_view(), name='PaymentMetod'),
    path('paymentmetod-delete/<int:id>/', PaymentMetodDeleteView.as_view(), name='PaymentMetoddelete'),
    
    
    re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),
    re_path(r"^static/(?P<path>.*)$", serve, {"document_root": settings.STATIC_ROOT}),
    
    
]           
    