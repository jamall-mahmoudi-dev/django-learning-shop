from django import template
from django.utils.translation import gettext as _
from products.services import latest_products, product_categories
register = template.Library()
@register.filter
def toman(value):
    try: amount = int(value)
    except (TypeError, ValueError): amount = 0
    return _("%(amount)s Toman") % {"amount": f"{amount:,}"}
@register.filter
def discount_percentage(product):
    return getattr(product, "discount_percent", 0) or 0
@register.filter
def translate_status(status):
    labels = {"pending": _("Pending payment"), "paid": _("Paid"), "shipped": _("Shipped"), "delivered": _("Delivered"), "cancelled": _("Cancelled")}
    return labels.get(status, status)
@register.simple_tag
def latest_products_count():
    from products.models import Product
    return Product.objects.filter(is_available=True).count()
@register.inclusion_tag("includes/latest_products.html")
def show_latest_products(): return {"latest_products": latest_products(5)}
@register.inclusion_tag("includes/product_categories.html")
def show_product_categories(): return {"categories": product_categories()}
