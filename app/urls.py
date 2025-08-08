from django.urls import path
from .import views
from . views import CategoryAPIView,ProductListView,CategoryWithProductsAPIView
from . views import CategoryAPIView,ProductListView,CategoryWithProductsAPIView,ContactDetailList,ContactDetailDetail,SliderListAPIview


urlpatterns = [
    path('sliders', SliderListAPIview.as_view(), name='sliders'),
    path('category', CategoryAPIView.as_view(), name='cateogry'), # Meat Category List 
    path('category/<uuid:category_id>/', CategoryWithProductsAPIView.as_view(), name='category-detail'),
    path('list', ProductListView.as_view(), name='productlist'), # all product
    path('details/<uuid:product_id>', ProductListView.as_view(), name='product_details'), # product details using slug
    path('contact-details/', ContactDetailList.as_view(), name='contact-detail-list'),
    path('contact-details/<int:pk>/', ContactDetailDetail.as_view(), name='contact-detail-detail'),
]
