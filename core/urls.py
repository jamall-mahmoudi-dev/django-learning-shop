from django.urls import path
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from orders.models import Order
from .views import HomePage
class OrderHistoryPage(LoginRequiredMixin, ListView):
    model = Order
    template_name = "orders/order_list.html"
    context_object_name = "orders"
    def get_queryset(self): return Order.objects.filter(user=self.request.user).prefetch_related("items")
urlpatterns = [path("", HomePage.as_view(), name="home"), path("orders/", OrderHistoryPage.as_view(), name="order-history")]
