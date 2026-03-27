from rest_framework.test import APITestCase
from django.urls import reverse
import json

class UserTest(APITestCase):

    def test_user_registration(self):
        url = reverse('user-registration')
        content = {
            "email": "a@example.com",
            "first_name": "John",
            "last_name": "Doe",
            "password": "password123"
        }
        response = self.client.post(url,data=content)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(bool(json.loads(response.content)),True)
        # To stop a duplicate account creation
        response = self.client.post(url,data=content)
        self.assertEqual(response.status_code, 400)
