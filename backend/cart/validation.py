from rest_framework import serializers

def validate_quantity(self, quantity):
    if quantity == 0:
        raise serializers.ValidationError("Quantity must not be 0")
    return quantity