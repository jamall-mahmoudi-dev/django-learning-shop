from django.test import TestCase
from rest_framework.test import APIClient
class RegistrationTests(TestCase):
    def test_registration_hashes_password(self):
        response = self.client.post("/api/v1/auth/register/", {"username": "student", "email": "student@example.com", "password": "Secure-pass-837!"}, content_type="application/json")
        self.assertEqual(response.status_code, 201)
        from django.contrib.auth import get_user_model
        user = get_user_model().objects.get(username="student")
        self.assertNotEqual(user.password, "Secure-pass-837!")

    def test_jwt_token_authenticates_me_endpoint(self):
        from django.contrib.auth import get_user_model
        get_user_model().objects.create_user(username="jwtstudent", password="Good-password-432!")
        response = self.client.post("/api/v1/auth/token/", {"username": "jwtstudent", "password": "Good-password-432!"}, content_type="application/json")
        self.assertEqual(response.status_code, 200)
        access = response.json()["access"]
        profile = self.client.get("/api/v1/auth/me/", HTTP_AUTHORIZATION=f"Bearer {access}")
        self.assertEqual(profile.status_code, 200)
        self.assertEqual(profile.json()["username"], "jwtstudent")
