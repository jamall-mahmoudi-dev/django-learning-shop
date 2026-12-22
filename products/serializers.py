from rest_framework import serializers
from .models import Category, Product
class CategorySerializer(serializers.ModelSerializer):
    class Meta: model = Category; fields = ("id", "name", "slug")
class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    final_price = serializers.IntegerField(read_only=True)
    class Meta: model = Product; fields = ("id", "name", "slug", "description", "category", "price", "discount_percent", "final_price", "is_available", "created_at")
