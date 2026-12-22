from django.urls import path
from .views import CartAPIView, CartItemCreateAPIView, CartItemDetailAPIView, cart_page, add_to_cart
urlpatterns = [
 path("cart/", CartAPIView.as_view(), name="api-cart"),
 path("cart/items/", CartItemCreateAPIView.as_view(), name="api-cart-items"),
 path("cart/items/<int:pk>/", CartItemDetailAPIView.as_view(), name="api-cart-item-detail"),
]
