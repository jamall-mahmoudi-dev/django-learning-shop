from django.core.cache import cache
from django.http import JsonResponse
from django.shortcuts import render
from django.utils.translation import gettext as _
from django.views.generic import TemplateView
from products.services import latest_products
def health(request):
    try: cache.set("health-check", "ok", 5); cache_ok = cache.get("health-check") == "ok"
    except Exception: cache_ok = False
    return JsonResponse({"status": "ok" if cache_ok else "degraded", "cache": cache_ok}, status=200 if cache_ok else 503)
class HomePage(TemplateView):
    template_name = "core/home.html"
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["latest_products"] = latest_products(5)
        context["page_title"] = _("Learn with practical courses")
        return context
