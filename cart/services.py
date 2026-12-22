from django.db import transaction
from .models import Cart, CartItem
def get_user_cart(user):
    cart, _ = Cart.objects.get_or_create(user=user)
    return Cart.objects.prefetch_related("items__product__category").get(pk=cart.pk)
def add_item(user, product, quantity=1):
    cart, _ = Cart.objects.get_or_create(user=user)
    with transaction.atomic():
        # همان قفلی که ثبت سفارش می‌گیرد؛ قلمی وسط checkout گم نمی‌شود.
        Cart.objects.select_for_update().get(pk=cart.pk)
        item, created = CartItem.objects.select_for_update().get_or_create(cart=cart, product=product, defaults={"quantity": quantity})
        if not created:
            item.quantity = min(item.quantity + quantity, 99)
            item.save(update_fields=["quantity"])
    return item
