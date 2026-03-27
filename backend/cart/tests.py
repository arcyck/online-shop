from rest_framework.test import APITestCase
from django.urls import reverse
from products.models import Products
from cart.models import Cart, CartItem

class CartTest(APITestCase):

    def setUp(self):
        self.products = Products.objects.create(
            name="Purple shirt",
            price= "20.99",
            description= "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.",
            image="https://placehold.co/600x400/png",
            category="Shirts"
        )
        self.carts = Cart.objects.all()
        self.cartitems = CartItem.objects.create(
            product=self.products,
            quantity=1
        )

    def test_add_product_to_cart(self):
        content = {
            "product": 1,
            "quantity": 5
        }
        url = reverse('add-to-cart')
        response = self.client.post(url,data=content)
        self.assertEqual(response.status_code, 200)

    def test_get_products(self):
        url = reverse('cart-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_delete_item_from_cart(self):
        url = reverse('delete-from-cart',kwargs={'pk': self.cartitems.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 204)
