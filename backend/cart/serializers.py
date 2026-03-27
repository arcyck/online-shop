from utils.dynamic_serializers import DynamicFieldsModelSerializer
from cart.models import CartItem, Cart
from products.serializers import ProductSerializer
from rest_framework import serializers

class CartItemSerializer(DynamicFieldsModelSerializer):
    product = ProductSerializer(fields={'id','name','price','image'})
    id = serializers.IntegerField()

    class Meta:
        model = CartItem
        fields = ('id','product','quantity')

class CartSerializer(DynamicFieldsModelSerializer):
    cartitem = CartItemSerializer(many=True, source='items')
    id = serializers.IntegerField()

    class Meta:
        model = Cart
        fields = ('id','cartitem','subtotal')

