from django.shortcuts import get_object_or_404
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from .models import Cart,CartItem, WishList
from .serializers import CartSerializer,CartItemListSerializer,WishListViewSerializer,WishListSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework import generics

class CartItemViews(APIView):

    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        user= self.request.user
        if user.is_staff and user.is_user:
            return Cart.objects.filter(customer=user)
        if user.is_staff and user.is_admin:
            return Cart.objects.all()


    

    def get(self, request, *args, **kwargs):
        queryset = self.get_queryset()  # Cart.objects.all()
        serializer = CartItemListSerializer(queryset, many=True)

        custom_response = {
            'data': serializer.data,
            'success': True,
            'status': status.HTTP_200_OK,
        }

        return Response(custom_response)
    
    def post(self, request):
        serializer = CartSerializer(data=request.data, context={'user': request.user})
        if serializer.is_valid():
            serializer.save()
            return Response({"msg": "Item added Successfully !", "data": serializer.data}, status=status.HTTP_200_OK)
        else:
            return Response({"data": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, *args, **kwargs):
        cart_id = kwargs.get('cart_id')
        user = request.user

        if not user.is_staff:
            return Response({"message": "Permission Denied", "success": False}, status=status.HTTP_403_FORBIDDEN)

        cart_item = get_object_or_404(Cart, cart_id=cart_id)
        cart_item.delete()
        return Response({"message": "Cart Deleted Successfully!", "success": True}, status=status.HTTP_200_OK)


class CartItemsDeleteUpdate(generics.DestroyAPIView, generics.UpdateAPIView):
    lookup_url_kwarg = 'cart_item_id'
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CartItem.objects.filter(cart__customer=self.request.user)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        new_quantity = request.data.get('items', [{}])[0].get('quantity', instance.quantity)

        try:
            new_quantity = int(new_quantity)
        except (TypeError, ValueError):
            return Response({"message": "Invalid quantity format.", "success": False}, status=status.HTTP_400_BAD_REQUEST)

        instance.quantity = new_quantity
        instance.save()

        return Response({"message": "Cart item updated successfully!", "success": True}, status=status.HTTP_200_OK)
        
    def destroy(self, request, *args, **kwargs):
        try:
            cartID = Cart.objects.get(customer=request.user)
            # cartID.delete()
            cart_item_id = self.kwargs['cart_item_id']
            cart_item = get_object_or_404(CartItem, cart=cartID, cart_item_id=cart_item_id)
            cart_item.delete()
            return Response({"message": "Cart Item Deleted Successfully!", "success": "true"}, status=status.HTTP_200_OK)

        except CartItem.DoesNotExist:
            return Response({"message": "Cart item not found!", "success": "false"}, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response({"message": "Cart  not found !", "success": "false"}, status=status.HTTP_400_BAD_REQUEST)
    



class WhichListAPIView(generics.DestroyAPIView, generics.RetrieveAPIView, generics.CreateAPIView):
    lookup_field ='id'
    serializer_class = WishListSerializer
    permission_classes = [IsAuthenticated]


    def get_queryset(self):
        print(self.request.user)
        user= self.request.user
        if user.is_staff:
            return WishList.objects.all()
        else:
            return WishList.objects.get(user = user)

    def get(self,  request, *args, **kwargs):
        try:
            instance = self.get_queryset()
            serializer =WishListViewSerializer(instance)
            data = serializer.data
            
            return Response({'data': data,"success":"true"}, status=status.HTTP_200_OK)

        except Exception as e:
            print(e)
            return Response({"message":"Sorry ! something wrong.","success":"false"}, status=status.HTTP_400_BAD_REQUEST)

    def post(self, request):
        serializer = WishListSerializer(data=request.data, context={'user': request.user})
        if serializer.is_valid():
            serializer.save()
            return Response({"msg": "Item added Successfully !", "data": serializer.data}, status=status.HTTP_200_OK)
        else:
            return Response({"data": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


    

