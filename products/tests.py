from django.template import Context, Template
from django.test import TestCase
from products.models import Category, Product
class ShopTemplateTagTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Python", slug="python")
        self.product = Product.objects.create(category=self.category, name="Python", slug="python-course", description="Course", price=12500000, discount_percent=20)
    def test_toman_filter(self):
        from django.utils.translation import override
        with override("fa"):
            output = Template("{% load shop_tags %}{{ value|toman }}").render(Context({"value": 12500000}))
        self.assertEqual(output, "12,500,000 تومان")
    def test_discount_filter(self):
        self.assertEqual(Template("{% load shop_tags %}{{ product|discount_percentage }}").render(Context({"product": self.product})), "20")
    def test_latest_products_tag(self):
        output = Template("{% load shop_tags %}{% show_latest_products %}").render(Context())
        self.assertIn("Python", output)

    def test_translate_status_filter(self):
        from django.utils.translation import override
        with override("fa"):
            output = Template("{% load shop_tags %}{{ value|translate_status }}").render(Context({"value": "shipped"}))
        self.assertEqual(output, "ارسال شده")

    def test_home_and_product_pages_render(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        self.assertEqual(self.client.get("/products/").status_code, 200)
        self.assertEqual(self.client.get(f"/products/{self.product.pk}/").status_code, 200)

    def test_saving_a_product_clears_the_cache(self):
        from django.core.cache import cache
        from products.services import latest_products
        cache.clear()
        latest_products(5)
        self.product.name = "Renamed"
        self.product.save()
        self.assertEqual(latest_products(5)[0].name, "Renamed")
