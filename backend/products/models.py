from django.db import models

class Products(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=65, decimal_places=2)
    description = models.CharField(max_length=255)
    image = models.URLField()
    category = models.CharField(default='',max_length=255)