from django.db import transaction
from django.utils.translation import gettext as _
from cart.models import Cart
from .models import Order, OrderItem
@transaction.atomic
def create_order(user):
    cart = Cart.objects.select_for_update().filter(user=user).first()
    if not cart: raise ValueError(_("Your cart is empty."))
    items = list(cart.items.select_related("product").all())
    if not items: raise ValueError(_("Your cart is empty."))
    order = Order.objects.create(user=user)
    order_items = []
    for item in items:
        if not item.product.is_available: raise ValueError(_("%(name)s is not available.") % {"name": item.product.name})
        order_items.append(OrderItem(order=order, product=item.product, product_name=item.product.name, unit_price=item.product.final_price, quantity=item.quantity))
    OrderItem.objects.bulk_create(order_items)
    order.total = sum(item.unit_price * item.quantity for item in order_items)
    order.save(update_fields=["total"])
    cart.items.all().delete()
    return order
