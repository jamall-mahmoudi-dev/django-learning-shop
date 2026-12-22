from django.views.generic import DetailView, ListView
from rest_framework import generics, permissions
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer
from .services import latest_products
class ProductListAPIView(generics.ListAPIView):
    serializer_class = ProductSerializer
    queryset = Product.objects.filter(is_available=True).select_related("category")
    filterset_fields = {"category__slug": ["exact"], "price": ["gte", "lte"], "is_available": ["exact"]}
    search_fields = ["name", "description", "category__name"]
    ordering_fields = ["price", "created_at", "name"]
class ProductDetailAPIView(generics.RetrieveAPIView):
    serializer_class = ProductSerializer
    queryset = Product.objects.filter(is_available=True).select_related("category")
    permission_classes = [permissions.AllowAny]
class CategoryListAPIView(generics.ListAPIView):
    serializer_class = CategorySerializer
    queryset = Category.objects.all()
    permission_classes = [permissions.AllowAny]
class ProductListPage(ListView):
    model = Product
    template_name = "products/product_list.html"
    context_object_name = "products"
    paginate_by = 12
    def get_queryset(self): return Product.objects.filter(is_available=True).select_related("category")
class ProductDetailPage(DetailView):
    model = Product
    template_name = "products/product_detail.html"
    queryset = Product.objects.filter(is_available=True).select_related("category")
