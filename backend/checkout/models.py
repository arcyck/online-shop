from django.db import models
from cart.models import Cart
from django.utils import timezone
from django.contrib.auth.models import User as AuthUser

class CheckoutInformation(models.Model):
    full_name = models.CharField(max_length=255, blank=False, null=False)
    address = models.CharField(max_length=255, blank=False, null=False)
    city = models.CharField(max_length=255, blank=False, null=False)
    zipcode = models.CharField(max_length=255, blank=False, null=False)
    card_number = models.CharField(max_length=255, blank=False, null=False)
    expiry_date = models.CharField(max_length=255, blank=False, null=False)
    cvv = models.CharField(max_length=255, blank=False, null=False)

class Order(models.Model):
    profile = models.ForeignKey(AuthUser, on_delete=models.CASCADE)
    checkout_information = models.ForeignKey(CheckoutInformation,on_delete=models.CASCADE)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    order_created = models.DateTimeField(default=timezone.now)