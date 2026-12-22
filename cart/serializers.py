from django.utils.translation import gettext as _
from rest_framework import serializers
from products.models import Product
from products.serializers import ProductSerializer
from .models import Cart, CartItem
class CartItemSerializer(serializers.ModelSerializer):
    product_id = serializers.PrimaryKeyRelatedField(source="product", queryset=Product.objects.filter(is_available=True), write_only=True)
    product = ProductSerializer(read_only=True)
    line_total = serializers.IntegerField(read_only=True)
    class Meta: model = CartItem; fields = ("id", "product", "product_id", "quantity", "line_total")
    def validate_product_id(self, product):
        if self.instance and product != self.instance.product:
            raise serializers.ValidationError(_("The product of a cart item cannot be changed."))
        return product
    def validate_quantity(self, value):
        if not 1 <= value <= 99: raise serializers.ValidationError(_("Quantity must be between 1 and 99."))
        return value
class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    total = serializers.SerializerMethodField()
    class Meta: model = Cart; fields = ("id", "items", "total", "updated_at")
    def get_total(self, obj): return sum(item.line_total for item in obj.items.all())
