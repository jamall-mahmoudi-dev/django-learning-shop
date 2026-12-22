<div dir="rtl" align="right">

# REST API

API قراردادی برای گفتگو میان client و server است. REST منابع را با URL نشان می‌دهد؛ HTTP request شامل روش، مسیر، header و گاهی body است. پاسخ HTTP شامل status code و بدنه است. `GET` خواندن، `POST` ساخت، `PATCH` تغییر بخشی و `DELETE` حذف است. JSON قالب متنی کلید/مقدار است.

Serializer دادهٔ ورودی را اعتبارسنجی می‌کند و مدل را به JSON تبدیل می‌کند. این پروژه برای فهرست محصول از `ListAPIView` و برای جزئیات از `RetrieveAPIView` استفاده می‌کند (generic view یعنی رفتارهای عمومی آماده). `APIView` کنترل مستقیم می‌دهد و در ایجاد سفارش استفاده شده است. ViewSet مجموعهٔ عملیات منبع را یکجا می‌گذارد؛ Router URL آن را خودکار می‌سازد. اینجا URLهای صریح برای یادگیری مسیرها خواناترند. Permission تعیین می‌کند چه کسی حق دسترسی دارد.

| Method | URL | کار | ورودی | پاسخ و کد |
|---|---|---|---|---|
| GET | `/api/v1/products/?search=python&ordering=price` | جست‌وجو/مرتب‌سازی محصول | query string | صفحهٔ JSON، 200 |
| GET | `/api/v1/products/1/` | محصول | — | محصول، 200 یا 404 |
| GET | `/api/v1/categories/` | دسته‌ها | — | فهرست، 200 |
| GET | `/api/v1/cart/` | سبد شخصی | — | سبد، 200؛ بی‌هویت 401 |
| POST | `/api/v1/cart/items/` | افزودن/افزایش قلم | `{"product_id":1,"quantity":2}` | قلم، 201؛ ورودی غلط 400 |
| PATCH | `/api/v1/cart/items/1/` | تغییر تعداد | `{"quantity":3}` | قلم، 200؛ قلم دیگری 404 |
| DELETE | `/api/v1/cart/items/1/` | حذف قلم | — | 204 یا 404 |
| GET/POST | `/api/v1/orders/` | فهرست/ساخت سفارش | POST بدون قیمت | سفارش، 200/201؛ سبد خالی 400 |
| GET | `/api/v1/orders/1/` | سفارش شخصی | — | 200 یا 404 |
| POST | `/api/v1/auth/register/` | ثبت‌نام | username,email,password | کاربر، 201؛ خطا 400 |
| POST | `/api/v1/auth/token/` | دریافت JWT | username,password | زوج token، 200؛ نامعتبر 401 |
| POST | `/api/v1/auth/token/refresh/` | تمدید | refresh | access، 200 |
| POST | `/api/v1/auth/token/verify/` | بررسی | token | 200 یا 401 |
| GET | `/api/v1/auth/me/` | کاربر جاری | — | اطلاعات کاربر، 200/401 |

Status codeهای مهم: 200 موفق، 201 ساخته شد، 204 موفق بدون بدنه، 400 ورودی نامعتبر، 401 نیاز به ورود، 403 ممنوع و 404 پیدا نشد.

<div dir="ltr">

```bash
curl 'http://localhost:8000/api/v1/products/?search=python&category__slug=programming&ordering=-price'
curl -X POST http://localhost:8000/api/v1/cart/items/ -H 'Authorization: Bearer TOKEN' -H 'Content-Type: application/json' -d '{"product_id":1,"quantity":2}'
curl -X POST http://localhost:8000/api/v1/orders/ -H 'Authorization: Bearer TOKEN'
```

</div>

ثبت سفارش در `transaction.atomic` انجام می‌شود: قفل سبد، خواندن قیمت کنونی از Product، ساخت snapshot و پاک‌کردن سبد. فیلد قیمت از client خوانده نمی‌شود. همهٔ querysetهای cart و order با کاربر جاری محدود شده‌اند.

</div>
