from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status
from products.models import Products
from products.serializers import ProductSerializer

class ProductTest(APITestCase):
    fixtures = ['products/fixtures/products.json']

    def setUp(self):
        self.products = Products.objects.all()

    def test_product_list(self):
        url = reverse('product-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreater(Products.objects.count(), 0)

    def test_product_details(self):
        product_instance_id = self.products.first()
        product_serializer = ProductSerializer(product_instance_id)
        url = reverse('product-detail',args=[product_instance_id.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), len(product_serializer.data)) 

    def test_product_category_filter(self):
        response = self.client.get('/api/products/?category=pants')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 3)

    def test_product_price_filter(self):
        response = self.client.get('/api/products/?min_price=10&max_price=15')
        self.assertEqual(response.status_code, status.HTTP_200_OK)