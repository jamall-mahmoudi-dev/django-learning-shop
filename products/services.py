from django.core.cache import cache
from .models import Category, Product
LATEST_PRODUCTS_KEY = "products:latest:v1"
CATEGORIES_KEY = "products:categories:v1"
def latest_products(limit=5):
    key = f"{LATEST_PRODUCTS_KEY}:{limit}"
    return cache.get_or_set(key, lambda: list(Product.objects.filter(is_available=True).select_related("category")[:limit]), 300)
def available_product_count():
    return Product.objects.filter(is_available=True).count()
def product_categories():
    return cache.get_or_set(CATEGORIES_KEY, lambda: list(Category.objects.all()), 600)
def invalidate_product_cache():
    cache.delete(CATEGORIES_KEY)
    for limit in (5,):
        cache.delete(f"{LATEST_PRODUCTS_KEY}:{limit}")
