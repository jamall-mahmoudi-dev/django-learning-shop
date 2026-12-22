from django.urls import path
from django.views.generic import CreateView
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
class RegisterPage(CreateView):
    model = get_user_model()
    form_class = UserCreationForm
    template_name = "registration/register.html"
    success_url = reverse_lazy("login")
urlpatterns = [path("", RegisterPage.as_view(), name="register")]
