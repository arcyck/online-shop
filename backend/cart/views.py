from decimal import Decimal
from rest_framework import generics, status
from cart.models import CartItem, Cart
from cart.serializers import CartSerializer, CartItemSerializer
from rest_framework.response import Response
from django.db.models import F, Sum
from products.models import Products
from django.shortcuts import get_object_or_404
from cart.utils import get_cart_session

class CartList(generics.ListAPIView):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer

    def get(self, request, *args, **kwargs):
        carts = get_cart_session(request)
        cartitem_list = CartItem.objects.filter(cart=carts[0])
        cost = cartitem_list.aggregate(
            total_price=Sum(F('quantity') * F('product__price'))
        )['total_price'] or Decimal(0.00)
        carts[0].subtotal = cost
        carts[0].save()
        cart_serializer = CartSerializer(carts[0])
        return Response(cart_serializer.data)

class AddToCart(generics.CreateAPIView):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer

    def post(self, request, *args, **kwargs):
        product_id = request.data.get('product')
        product_instance = get_object_or_404(Products, id=product_id)
        product_quantity = request.data.get('quantity',1)
        carts = get_cart_session(request)
        cartitem_instance = CartItem(
            product=product_instance,
            quantity=product_quantity,
            cart=carts[0]
        )
        cartitem_instance.save()
        return Response(status=status.HTTP_200_OK)
        
class DeleteItemFromCart(generics.DestroyAPIView):
    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializer

class UpdateProductQuantity(generics.UpdateAPIView):
    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializer

    def put(self, request, *args, **kwargs):
        pass