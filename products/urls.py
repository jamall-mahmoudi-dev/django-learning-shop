from django.urls import path
from . import views
urlpatterns = [
 path("products/", views.ProductListAPIView.as_view(), name="api-products"),
 path("products/<int:pk>/", views.ProductDetailAPIView.as_view(), name="api-product-detail"),
 path("categories/", views.CategoryListAPIView.as_view(), name="api-categories"),
]
