from utils.dynamic_serializers import DynamicFieldsModelSerializer
from checkout.models import CheckoutInformation, Order
from cart.serializers import CartSerializer
from users.serializer import AuthUserSerializer
from django.contrib.auth.models import User as AuthUser
from cart.models import Cart
from rest_framework import serializers

class CheckoutInformationSerializer(DynamicFieldsModelSerializer):

    class Meta:
        model = CheckoutInformation
        fields = ('full_name','address','city','zipcode', 'card_number','expiry_date','cvv')


class OrderSerializer(DynamicFieldsModelSerializer):
    checkout_information = CheckoutInformationSerializer(read_only=False)
    cart = CartSerializer(read_only=False,fields={'id','cartitem','subtotal'})
    profile = AuthUserSerializer(fields={'email','first_name','last_name'})
    id = serializers.IntegerField(required=False, read_only=False)

    class Meta:
        model = Order
        fields = ('id','profile','checkout_information','cart','order_created')

    def create(self, validated_data):
        checkout_information_instance = validated_data.get('checkout_information')
        cart_instance = validated_data.get('cart')
        cart_id = cart_instance.get('id')
        profile_instance = validated_data.pop('profile')
        checkout_information_object = CheckoutInformation.objects.create(**checkout_information_instance)
        cart_object = Cart.objects.get(id=cart_id)
        profile_object = AuthUser.objects.get(**profile_instance)
        order = Order.objects.create(
            profile=profile_object,
            checkout_information=checkout_information_object,
            cart=cart_object
        )
        return order