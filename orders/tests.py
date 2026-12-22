from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient
from cart.models import Cart, CartItem
from products.models import Category, Product
from orders.models import Order
class OrderAPITests(TestCase):
    def test_order_uses_server_price_and_clears_cart(self):
        user = get_user_model().objects.create_user(username="buyer", password="password-123")
        category = Category.objects.create(name="AI", slug="ai")
        product = Product.objects.create(category=category, name="AI", slug="ai-course", description="Course", price=12000, discount_percent=25)
        cart = Cart.objects.create(user=user); CartItem.objects.create(cart=cart, product=product, quantity=2)
        client = APIClient(); client.force_authenticate(user)
        response = client.post("/api/v1/orders/", {"total": 1}, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["total"], 18000)
        self.assertFalse(cart.items.exists())
        self.assertEqual(Order.objects.get().items.get().unit_price, 9000)

    def test_user_cannot_read_another_users_order(self):
        owner = get_user_model().objects.create_user(username="owner", password="password-123")
        other = get_user_model().objects.create_user(username="other", password="password-123")
        order = Order.objects.create(user=owner, total=100)
        client = APIClient(); client.force_authenticate(other)
        response = client.get(f"/api/v1/orders/{order.pk}/")
        self.assertEqual(response.status_code, 404)
