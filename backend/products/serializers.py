from products.models import Products
from utils.dynamic_serializers import DynamicFieldsModelSerializer

class ProductSerializer(DynamicFieldsModelSerializer):
    class Meta:
        model = Products
        fields = ('id', 'name', 'price', 'description','image','category')
