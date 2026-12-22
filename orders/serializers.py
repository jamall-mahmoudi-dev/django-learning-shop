from rest_framework import serializers
from .models import Order, OrderItem
class OrderItemSerializer(serializers.ModelSerializer):
    line_total = serializers.IntegerField(read_only=True)
    class Meta: model = OrderItem; fields = ("product_name", "unit_price", "quantity", "line_total")
class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    class Meta: model = Order; fields = ("id", "status", "total", "items", "created_at")
class OrderCreateSerializer(serializers.Serializer):
    def create(self, validated_data):
        from .services import create_order
        return create_order(self.context["request"].user)
