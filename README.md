# فروشگاه آموزشی Django

**Real-World Django Backend Development: From Template Tags to Docker** یک پروژهٔ آموزشی فروش دوره است. هدف آن نشان دادن اتصال قالب‌های Django، تگ‌های سفارشی، REST API، JWT، PostgreSQL، Redis و Docker در یک برنامهٔ کوچک و قابل‌فهم است.

## هدف‌های یادگیری

- ساخت مدل و جداسازی مسئولیت‌ها در پنج اپلیکیشن.
- ساخت فیلترها و تگ‌های سفارشی و استفاده از آن‌ها در صفحات واقعی.
- ساخت API صفحه‌بندی‌شده با جست‌وجو، فیلتر و مرتب‌سازی.
- ثبت‌نام و احراز هویت API با JWT؛ استفاده از نشست Django برای صفحات HTML.
- ثبت سفارش امن با محاسبهٔ قیمت در سرور و تراکنش پایگاه داده.
- ترجمهٔ فارسی و انگلیسی، کش Redis و اجرای سرویس‌ها با Compose.

## فناوری‌ها

Python 3.12، Django 5.2، DRF، SimpleJWT، django-filter، drf-spectacular، PostgreSQL 16، Redis 7، Docker Compose و pgAdmin.

## معماری

```mermaid
flowchart LR
  Browser[مرورگر و قالب‌های Django] --> Web[Django: accounts / products / cart / orders / core]
  Client[برنامهٔ API] -->|JWT Bearer| Web
  Web --> DB[(PostgreSQL)]
  Web --> Cache[(Redis cache)]
  Admin[pgAdmin] --> DB
```

هر اپلیکیشن یک حوزهٔ مشخص را نگه می‌دارد. `orders.services.create_order` مسئول ساخت سفارش است و قیمت را از مدل محصول می‌گیرد؛ قالب یا درخواست مشتری نمی‌تواند قیمت سفارش را تعیین کند. تگ‌های قالب صرفاً برای نمایش‌اند و منطق اصلی در مدل یا service قرار دارد.

## ساختار مهم

```text
accounts/       ثبت‌نام، پروفایل API و JWT
products/       Category، Product، API و فیلترها/تگ‌های قالب
cart/           سبد کاربر، API و تگ‌های سبد
orders/         سفارش و ثبت سفارش تراکنشی
core/           صفحهٔ خانه و health check
config/         تنظیمات و URLهای پروژه
templates/      قالب‌های مشترک و قطعات inclusion tag
static/         CSS
locale/         فایل‌های ترجمه
docs/           درس‌های فارسی و تمرین‌ها
```

## پیش‌نیاز اوبونتو

Docker Engine و افزونهٔ Docker Compose V2 را نصب کنید. برای توسعهٔ بدون Docker به Python 3.12 و gettext نیز نیاز است. ترجمه با `makemessages` از gettext سیستم استفاده می‌کند.

```bash
sudo apt update
sudo apt install -y gettext
cp .env.example .env
```

قبل از اجرای Compose مقدارهای `.env` را تنظیم کنید. در محیط واقعی `SECRET_KEY` و گذرواژه‌ها باید تصادفی و محرمانه باشند و `DEBUG=False` شود.

## اجرای پروژه

```bash
docker compose up --build -d
docker compose ps
docker compose logs -f web
```

سرویس وب در [http://localhost:8000](http://localhost:8000)، مستندات Swagger در [http://localhost:8000/api/docs/](http://localhost:8000/api/docs/) و pgAdmin در [http://localhost:5050](http://localhost:5050) در دسترس است. در pgAdmin یک سرور بسازید و از `db` به‌عنوان hostname، پورت `5432` و مقدارهای DB موجود در `.env` استفاده کنید.

کانتینر وب هنگام آغاز migration و جمع‌آوری فایل‌های static را اجرا می‌کند. دستورهای دستی:

```bash
docker compose exec web bash
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
docker compose exec web python manage.py loaddata initial_data.json
docker compose exec web python manage.py test
docker compose exec web python manage.py compilemessages
```

در این نمونه fixture با نام `initial_data.json` در `products/fixtures/` است و Django آن را با همین نام پیدا می‌کند.

## صفحات و زبان

صفحه‌های خانه، فهرست و جزئیات محصول، سبد، سفارش‌ها، ورود و ثبت‌نام ساخته شده‌اند. فرم زبان در سربرگ از `set_language` استفاده می‌کند. برای فارسی جهت صفحه RTL و برای انگلیسی LTR است. صفحات HTML از نشست Django استفاده می‌کنند؛ API با access token در سرآیند `Authorization: Bearer …` کار می‌کند.

## API

| روش | مسیر | کاربرد | احراز هویت |
|---|---|---|---|
| GET | `/api/v1/products/` | فهرست، جست‌وجو و فیلتر محصول | اختیاری |
| GET | `/api/v1/products/{id}/` | جزئیات محصول | اختیاری |
| GET | `/api/v1/categories/` | دسته‌ها | اختیاری |
| GET | `/api/v1/cart/` | سبد خود کاربر | لازم |
| POST | `/api/v1/cart/items/` | افزودن کالا؛ `product_id`, `quantity` | لازم |
| PATCH/DELETE | `/api/v1/cart/items/{id}/` | تغییر/حذف قلم متعلق به کاربر | لازم |
| GET/POST | `/api/v1/orders/` | تاریخچه/ثبت سفارش از سبد | لازم |
| GET | `/api/v1/orders/{id}/` | جزئیات سفارش متعلق به کاربر | لازم |
| POST | `/api/v1/auth/register/` | ساخت کاربر | آزاد |
| POST | `/api/v1/auth/token/` | دریافت access و refresh | آزاد |
| POST | `/api/v1/auth/token/refresh/` | تمدید access | آزاد |
| POST | `/api/v1/auth/token/verify/` | بررسی token | آزاد |
| GET | `/api/v1/auth/me/` | کاربر جاری | لازم |

مثال:

```bash
curl 'http://localhost:8000/api/v1/products/?search=django&ordering=-price&page=1'
curl -X POST http://localhost:8000/api/v1/auth/token/ -H 'Content-Type: application/json' -d '{"username":"student","password":"your-password"}'
curl http://localhost:8000/api/v1/auth/me/ -H 'Authorization: Bearer ACCESS_TOKEN'
curl -X POST http://localhost:8000/api/v1/cart/items/ -H 'Authorization: Bearer ACCESS_TOKEN' -H 'Content-Type: application/json' -d '{"product_id":1,"quantity":2}'
curl -X POST http://localhost:8000/api/v1/orders/ -H 'Authorization: Bearer ACCESS_TOKEN'
```

خطاهای اعتبارسنجی معمولاً `400`، درخواست بدون اعتبار `401`، منبع ناموجود `404` و ساخت موفق `201` است. DRF Serializer دادهٔ JSON را اعتبارسنجی و به آبجکت‌های پایتون تبدیل می‌کند. `APIView` کنترل مستقیم درخواست را می‌دهد؛ `GenericAPIView` و کلاس‌های generic عملیات رایج CRUD را آماده می‌کنند. Router برای ViewSetها مسیر تولید می‌کند؛ این پروژه برای شفافیت از URLهای صریح استفاده می‌کند.

## تگ‌های قالب

فیلترهای `toman`، `discount_percentage` و `translate_status` در `products/templatetags/shop_tags.py` ثبت شده‌اند. تگ‌های `cart_items_count` و `total_orders_count` شمارنده هستند؛ `latest_products_count` شمار محصول‌های موجود است. inclusion tags رندر قطعات آخرین محصولات، دسته‌ها و خلاصهٔ سبد را انجام می‌دهند. استفاده در قالب:

```django
{% load shop_tags cart_tags %}
{{ product.price|toman }}
{% cart_items_count request.user as total %}{{ total }}
{% show_latest_products %}
```

هر اپ دارای پوشهٔ `templatetags` است و `{% load shop_tags %}` نام ماژول پایتون را بارگذاری می‌کند. تگ نمایش را از منطق خرید جدا نگه می‌دارد.

## Redis و کارایی

آخرین محصولات و دسته‌ها با کلیدهای نسخه‌دار و انقضای ۵ و ۱۰ دقیقه cache می‌شوند. signalهای ذخیره/حذف محصول و دسته، کلیدهای عمومی را پاک می‌کنند. سبد کاربر در cache مشترک قرار نمی‌گیرد. `select_related` برای رابطهٔ تکی و `prefetch_related` برای مجموعهٔ رابطه‌ها جلوی queryهای تکراری در حلقه‌ها را می‌گیرد. health check در `/health/` وضعیت دسترسی cache را نیز بررسی می‌کند.

## Docker و داده

`web` به `db` و `redis` از طریق نام سرویس Compose متصل می‌شود، نه `localhost`؛ هر سرویس hostname شبکهٔ داخلی دارد. PostgreSQL و Redis دادهٔ پایدار در volume دارند. فقط وب و pgAdmin پورت میزبان می‌گیرند؛ PostgreSQL و Redis مستقیماً منتشر نشده‌اند.

```bash
docker compose logs db
docker compose logs redis
docker compose logs pgadmin
docker compose exec db pg_isready
docker compose exec redis redis-cli ping
docker compose stop
docker compose down
```

`stop` کانتینرها را متوقف می‌کند؛ `down` کانتینرها و شبکه را حذف می‌کند اما volumeها را نگه می‌دارد؛ `down -v` volumeها و همهٔ دادهٔ پایدار را هم حذف می‌کند.

## آزمون‌ها

```bash
docker compose exec web python manage.py test
```

آزمون‌ها فیلتر و inclusion tag، هش رمز ثبت‌نام، مالکیت سبد و محاسبهٔ مبلغ سفارش از قیمت سرور را پوشش می‌دهند. اجرای واقعی آن‌ها نیازمند سرویس‌های Compose روشن است.

آزمون سریع بدون Docker (SQLite و کش حافظه):

```bash
pip install -r requirements.txt
python manage.py test --settings=config.test_settings
```

## راهنمای درس‌ها

- [معماری و نقشهٔ اجرا](docs/01-معماری-و-نقشه.md)
- [مدل‌ها و PostgreSQL](docs/02-مدل-و-پایگاه-داده.md)
- [تگ‌ها و فیلترهای سفارشی](docs/03-تگ-های-قالب.md)
- [REST API](docs/04-rest-api.md)
- [JWT و نشست‌ها](docs/05-jwt.md)
- [ترجمه و راست‌چین](docs/06-i18n.md)
- [Redis و کارایی](docs/07-کش-و-کارایی.md)
- [Docker و اجرای اوبونتو](docs/08-docker-و-اجرا.md)
- [تمرین‌های دانشجو](docs/23-student-exercises.md)
- [پاسخ‌نامهٔ مدرس](docs/24-instructor-solutions.md)
