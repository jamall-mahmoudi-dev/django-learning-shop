from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView
from .views import RegisterAPIView, MeAPIView
urlpatterns = [
 path("register/", RegisterAPIView.as_view(), name="api-register"),
 path("token/", TokenObtainPairView.as_view(), name="token-obtain-pair"),
 path("token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
 path("token/verify/", TokenVerifyView.as_view(), name="token-verify"),
 path("me/", MeAPIView.as_view(), name="api-me"),
]
