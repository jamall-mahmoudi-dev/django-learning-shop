from decimal import Decimal
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    class Meta:
        ordering = ["name"]
        verbose_name_plural = "categories"
    def __str__(self): return self.name
class Product(models.Model):
    category = models.ForeignKey(Category, related_name="products", on_delete=models.PROTECT)
    name = models.CharField(max_length=180)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    price = models.PositiveIntegerField(help_text="Price in toman")
    discount_percent = models.PositiveSmallIntegerField(default=0, validators=[MaxValueValidator(100)])
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta: ordering = ["-created_at"]
    def __str__(self): return self.name
    @property
    def final_price(self):
        return int(Decimal(self.price) * (100 - self.discount_percent) / 100)
