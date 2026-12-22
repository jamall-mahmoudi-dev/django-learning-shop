from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from .models import Category, Product
from .services import invalidate_product_cache


# توابع سطح ماژول از بین نمی‌روند؛ lambda داخل ready() با ارجاع ضعیف حذف می‌شد.
@receiver([post_save, post_delete], sender=Product)
@receiver([post_save, post_delete], sender=Category)
def clear_catalog_cache(sender, **kwargs):
    invalidate_product_cache()
