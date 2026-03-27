from django.db import models
from products.models import Products
from django.contrib.auth.models import User as AuthUser
from django.utils import timezone

class CartItem(models.Model):
    product = models.ForeignKey(Products,on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    cart = models.ForeignKey('Cart',on_delete=models.CASCADE,null=True,blank=True, related_name='items')

class Cart(models.Model):
    profile = models.OneToOneField(AuthUser, on_delete=models.CASCADE, null=True, blank=True)
    subtotal = models.DecimalField(max_digits=65, decimal_places=2, default=0.00)
    cart_creation = models.DateTimeField(default=timezone.now)
    session_id = models.CharField(max_length=256, null=True, blank=True)