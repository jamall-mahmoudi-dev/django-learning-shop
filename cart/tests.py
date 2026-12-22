from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient
from products.models import Category, Product
class CartAPITests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="a", password="password-123")
        category = Category.objects.create(name="Django", slug="django")
        self.product = Product.objects.create(category=category, name="Django", slug="django-course", description="Course", price=1000)
        self.client = APIClient(); self.client.force_authenticate(self.user)
    def test_add_and_read_own_cart(self):
        response = self.client.post("/api/v1/cart/items/", {"product_id": self.product.pk, "quantity": 2}, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(self.client.get("/api/v1/cart/").data["total"], 2000)

    def test_user_cannot_modify_another_users_cart_item(self):
        from cart.models import Cart, CartItem
        other = get_user_model().objects.create_user(username="b", password="password-123")
        cart = Cart.objects.create(user=other)
        item = CartItem.objects.create(cart=cart, product=self.product, quantity=1)
        response = self.client.patch(f"/api/v1/cart/items/{item.pk}/", {"quantity": 3}, format="json")
        self.assertEqual(response.status_code, 404)

    def test_cart_page_renders_for_authenticated_user(self):
        self.client.force_login(self.user)
        response = self.client.get("/cart/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "سبد خرید")
        self.assertContains(response, 'dir="rtl"')

    def test_quantity_defaults_to_one(self):
        response = self.client.post("/api/v1/cart/items/", {"product_id": self.product.pk}, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["quantity"], 1)

    def test_cart_item_product_cannot_change(self):
        first = self.client.post("/api/v1/cart/items/", {"product_id": self.product.pk}, format="json")
        other = Product.objects.create(category=self.product.category, name="Other", slug="other", description="x", price=1)
        response = self.client.patch(f"/api/v1/cart/items/{first.data['id']}/", {"product_id": other.pk}, format="json")
        self.assertEqual(response.status_code, 400)
