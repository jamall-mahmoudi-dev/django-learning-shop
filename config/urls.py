from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path
from django.views.i18n import set_language
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from core.views import health
from cart.views import cart_page, add_to_cart, create_order_page
from products.views import ProductListPage, ProductDetailPage
urlpatterns = [
 path("admin/", admin.site.urls), path("", include("core.urls")),
 path("products/", ProductListPage.as_view(), name="product-list"), path("products/<int:pk>/", ProductDetailPage.as_view(), name="product-detail"),
 path("cart/", cart_page, name="cart-page"), path("cart/add/<int:product_id>/", add_to_cart, name="add-to-cart"), path("cart/checkout/", create_order_page, name="checkout"),
 path("accounts/login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
 path("accounts/logout/", auth_views.LogoutView.as_view(), name="logout"),
 path("accounts/register/", include("accounts.web_urls")),
 path("i18n/setlang/", set_language, name="set_language"), path("health/", health, name="health"),
 path("api/v1/auth/", include("accounts.urls")), path("api/v1/", include("products.urls")),
 path("api/v1/", include("cart.urls")), path("api/v1/", include("orders.urls")),
 path("api/schema/", SpectacularAPIView.as_view(), name="schema"), path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
]
