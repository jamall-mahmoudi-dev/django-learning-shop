from django import template
from cart.models import Cart
from django.db.models import Sum
register = template.Library()
@register.simple_tag
def cart_items_count(user):
    if not getattr(user, "is_authenticated", False): return 0
    return Cart.objects.filter(user=user).aggregate(total=Sum("items__quantity"))["total"] or 0
@register.simple_tag
def total_orders_count(user):
    if not getattr(user, "is_authenticated", False): return 0
    return user.orders.count()
@register.inclusion_tag("includes/cart_summary.html", takes_context=True)
def show_cart_summary(context):
    request = context.get("request")
    cart = None
    if request and request.user.is_authenticated:
        cart = Cart.objects.filter(user=request.user).prefetch_related("items__product").first()
    items = list(cart.items.select_related("product")) if cart else []
    return {"cart": cart, "items": items, "item_count": sum(item.quantity for item in items), "total": sum(item.line_total for item in items), "request": request}
