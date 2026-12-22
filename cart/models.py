from django.conf import settings
from django.db import models
from products.models import Product
class Cart(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, related_name="cart", on_delete=models.CASCADE)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self): return f"Cart for {self.user}"
class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default=1)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["cart", "product"], name="unique_product_per_cart")]
    @property
    def line_total(self): return self.product.final_price * self.quantity
