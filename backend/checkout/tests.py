from rest_framework.test import APITestCase, APIClient
from django.urls import reverse
from checkout.models import CheckoutInformation
from django.contrib.auth.models import User
from cart.models import Cart, CartItem
from products.models import Products

# Create your tests here.
class CheckoutTest(APITestCase):
    def setUp(self):
        self.checkout_json = {
            "profile": {
                "email": "a@example.com",
                "first_name": "John",
                "last_name": "Doe"
            },
            "checkout_information": {
                "full_name": "John Doe",
                "address": "123 Any town",
                "city": "Real City",
                "zipcode": "12345",
                "card_number": "1234567890123456",
                "expiry_date": "12/3",
                "cvv": 123
            },
            "cart": {
                "id": 1,
                "cartitem": [
                {
                    "id": 1,
                    "product": {
                    "id": 6,
                    "name": "Cargo pants",
                    "price": "15.00",
                    "image": "https://placehold.co/600x400/png"
                    },
                    "quantity": 5
                }
                ],
                "subtotal": "75.00"
            }
        }
        self.user = User.objects.create_user(
            username="a@example.com",
            email="a@example.com",
            first_name="John",
            last_name="Doe",
            password="password123"
        )  
        self.api_client = APIClient()
        self.products = Products.objects.create(
            name="Cargo pants",
            price= "15.00",
            description= "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.",
            image="https://placehold.co/600x400/png",
            category="Pants"
        )
        self.cartitems = CartItem.objects.create(
            product=self.products,
            quantity=1
        )
        self.checkout_information = CheckoutInformation.objects.create(
            full_name="John Doe",
            address="123 Any town",
            city="Real City",
            zipcode="12345",
            card_number="1234567890123456",
            expiry_date="12/3",
            cvv=123
        )
        self.session_key =  self.api_client.session.session_key
        self.carts = Cart.objects.create(
            profile=self.user,
            subtotal=75.00,
            session_id=self.session_key
        )

        self.api_client.force_authenticate(user=self.user)
    
    def test_checkout_cart(self):
        url = reverse('place-order')
        response = self.api_client.post(url,data=self.checkout_json,format='json')
        self.assertEqual(response.status_code, 200)
