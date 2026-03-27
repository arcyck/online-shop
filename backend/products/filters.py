from django_filters import FilterSet, CharFilter, NumberFilter
from products.models import Products

class ProductFilter(FilterSet):
    category = CharFilter(field_name='category',lookup_expr='icontains')
    min_price = NumberFilter(field_name="price", lookup_expr='gte')
    max_price = NumberFilter(field_name="price", lookup_expr='lte')

    class Meta:
        model = Products
        fields = ('category','price',)