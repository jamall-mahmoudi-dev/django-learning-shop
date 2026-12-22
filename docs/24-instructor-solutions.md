<div dir="rtl" align="right">

# پاسخ‌نامه یس اصلی

این جواب‌ها نمونه‌اند؛ می‌توان راه‌حل دیگری پذیرفت اگر مرزهای امنیت و کارایی حفظ شوند.

1. در `products/templatetags/shop_tags.py` فیلتر `@register.filter def toman(value): return f"{int(value):,} تومان"` را با مدیریت ورودی نامعتبر اضافه و مشابه تست `test_toman_filter` را اجرا کنید.
2. `@register.simple_tag def available_count(): return Product.objects.filter(is_available=True).count()`؛ نتیجه را با `{% available_count as count %}` نمایش دهید.
3. برای کاربر واردشده `Cart.objects.filter(user=user).aggregate(total=Sum("items__quantity"))["total"] or 0`؛ برای ناشناس صفر و برای دو کاربر آزمون جداسازی بنویسید.
4. تابع `@register.inclusion_tag("includes/popular_products.html")` یک queryset محدود و `select_related("category")` را در context با کلید `products` برگرداند؛ template حلقه را render کند.
5. مدل/serializer، سپس `generics.ListAPIView` و `path("...", View.as_view())` را اضافه کنید. تست `APIClient.get()` باید JSON معتبر و status 200 ببیند.
6. در ProductListAPIView `search_fields = ["name", "description"]` و backend جست‌وجو فعال باشد؛ `?search=python` را بررسی کنید.
7. `permission_classes = [IsAuthenticated]`؛ بدون token پاسخ 401 و با `force_authenticate` پاسخ 200.
8. ابتدا token را از `/api/v1/auth/token/` بگیرید؛ سپس `POST /api/v1/auth/token/refresh/` با `{"refresh":"..."}`. Refresh منقضی یا خراب باید 401 دهد.
9. متن template را `{% trans "New label" %}` کنید، `django-admin makemessages -l fa` اجرا و `msgstr` فارسی را تکمیل کنید؛ سپس `compilemessages`.
10. در admin Category بسازید؛ Product را انتخاب کنید؛ `/api/v1/categories/` و فیلتر محصول را ببینید.
11. از `cache.get_or_set("products:count:v1", lambda: Product.objects.count(), 60)` استفاده کنید؛ در shell `cache.delete` برای مشاهدهٔ miss.
12. signal `post_save` برای Product را به تابعی وصل کنید که کلید `products:count:v1` را حذف کند؛ آزمون ابتدا مقدار را cache و بعد محصول را ذخیره کند.
13. در pgAdmin `Add New Server`: host `db`, port `5432`, database/user/password از `.env`; در Schemas > public > Tables جدول‌ها را می‌بینید.
14. `docker compose exec web python manage.py createsuperuser`; fixture حاضر با `docker compose exec web python manage.py loaddata initial_data.json` بارگذاری می‌شود.
15. `Template("{% load shop_tags %}{{ value|translate_status }}").render(Context({"value":"shipped"}))` باید `ارسال شده` باشد.
16. queryset جزئیات باید `Order.objects.filter(user=self.request.user)` باشد. با کاربر دوم همان URL را فراخوانی کنید؛ نتیجه 404 است.
17. از `CaptureQueriesContext(connection)` یا Django Debug Toolbar در محیط توسعه استفاده کنید. `select_related("category")` تعداد query را مستقل از تعداد محصول ثابت می‌کند.
18. در `CartItemSerializer.validate_quantity` مقدار را بین 1 و 99 محدود کنید؛ `APIClient` مقدار 0 و 100 را ارسال کند و 400 بگیرد.

پس از هر تغییر `docker compose exec web python manage.py test` و در تغییر مدل `makemigrations`/`migrate` را اجرا کنید.

</div>
