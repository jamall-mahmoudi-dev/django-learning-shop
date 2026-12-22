from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST
from drf_spectacular.utils import extend_schema
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Cart, CartItem
from .serializers import CartItemSerializer, CartSerializer
from .services import add_item, get_user_cart
class CartAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    @extend_schema(responses=CartSerializer)
    def get(self, request): return Response(CartSerializer(get_user_cart(request.user)).data)
class CartItemCreateAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    @extend_schema(request=CartItemSerializer, responses={201: CartItemSerializer})
    def post(self, request):
        serializer = CartItemSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item = add_item(request.user, serializer.validated_data["product"], serializer.validated_data.get("quantity", 1))
        return Response(CartItemSerializer(item).data, status=status.HTTP_201_CREATED)
class CartItemDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CartItemSerializer
    permission_classes = [permissions.IsAuthenticated]
    http_method_names = ["patch", "delete", "head", "options"]
    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False): return CartItem.objects.none()
        return CartItem.objects.filter(cart__user=self.request.user).select_related("product", "product__category")
@login_required
def cart_page(request): return render(request, "cart/cart.html", {"cart": get_user_cart(request.user)})
@login_required
@require_POST
def add_to_cart(request, product_id):
    from products.models import Product
    product = get_object_or_404(Product, pk=product_id, is_available=True)
    add_item(request.user, product)
    return redirect("cart-page")

@login_required
@require_POST
def create_order_page(request):
    from django.contrib import messages
    from django.core.exceptions import ValidationError
    from orders.services import create_order
    try:
        order = create_order(request.user)
    except ValueError as exc:
        messages.error(request, str(exc))
        return redirect("cart-page")
    messages.success(request, _("Order #%(id)s has been placed.") % {"id": order.pk})
    return redirect("order-history")
