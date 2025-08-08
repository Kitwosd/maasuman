from django.shortcuts import render
from rest_framework import generics
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Category,Product,Slider
from . serializers import CategorySerializer,ProductSerializer,CategoryWithProductSerializer,SliderSerializers
from django.db.models import Q

from app2.models import *
from . serializers import CategorySerializer,ProductSerializer,CategoryWithProductSerializer,ContactDetailSerializer



class SliderListAPIview(generics.ListAPIView):
    serializer_class = SliderSerializers

    def list(self, request, *args, **kwargs):
        queryset = Slider.objects.all()
        serializer = self.serializer_class(queryset, many=True)
        return Response({'data': serializer.data}, status=status.HTTP_200_OK)
            
            
#category with category details
class CategoryAPIView(generics.ListAPIView):
    serializer_class = CategorySerializer
    def get_queryset(self):
        id = self.kwargs.get('id')  
        if id:
            queryset = Category.objects.filter(
                Q(category_id=id ) 
            )
        else:
            queryset = Category.objects.all()
        
        return queryset
    def list(self, request, *args, **kwargs):
        response = super().list(request, *args, **kwargs)
        data = response.data  

        custom_response = {
            'data': data,
            'message': 'All Categories',
            'success': True,
            'status': status.HTTP_200_OK,
        }

        return Response(custom_response)
    
# category related product list
class CategoryWithProductsAPIView(generics.RetrieveAPIView):
    serializer_class = CategoryWithProductSerializer
    queryset = Category.objects.all()
    lookup_field = 'category_id'

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        
        custom_response = {
            'data': serializer.data,
            'message': 'Category with related products',
            'success': True,
            'status': status.HTTP_200_OK,
        }

        return Response(custom_response)

    
# product list and details 
class ProductListView(generics.ListAPIView):
    serializer_class =ProductSerializer
    def get_queryset(self):
        id = self.kwargs.get('product_id')  
        if id:
            queryset = Product.objects.filter(
                Q(product_id=id ) 
            )
        else:
            queryset = Product.objects.all()
        
        return queryset
    def list(self, request, *args, **kwargs):
        response = super().list(request, *args, **kwargs)
        data = response.data  

        custom_response = {
            'data': data,
            'message': 'Product List',
            'success': True,
            'status': status.HTTP_200_OK,
        }

        return Response(custom_response)
        
        
        
        
class ContactDetailList(generics.ListCreateAPIView):
    queryset = ContactDetail.objects.all()
    serializer_class = ContactDetailSerializer
    
class ContactDetailDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = ContactDetail.objects.all()
    serializer_class = ContactDetailSerializer