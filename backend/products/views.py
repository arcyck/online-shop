from products.serializers import ProductSerializer
from products.models import Products
from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend
from products.filters import ProductFilter
from rest_framework.filters import SearchFilter, OrderingFilter

class ProductList(generics.ListAPIView):
    queryset = Products.objects.all()
    serializer_class = ProductSerializer
    filter_backends = (DjangoFilterBackend,SearchFilter,OrderingFilter,)
    filterset_fields = ('category','price',)
    filterset_class = ProductFilter
    search_fields = ('name',)
    ordering_fields = ('price',)

class ProductDetail(generics.RetrieveAPIView):
    queryset = Products.objects.all()
    serializer_class = ProductSerializer
