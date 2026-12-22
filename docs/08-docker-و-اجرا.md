<div dir="rtl" align="right">

# Docker و اجرای اوبونتو

Image قالب قابل تکرار اجرای برنامه است؛ container نمونهٔ در حال اجراست. Compose چند container و شبکه/volume آن‌ها را در یک فایل تعریف می‌کند. سرویس `web` پایتون ۳.۱۲ و Django، `db` PostgreSQL 16، `redis` نسخهٔ ۷ و `pgadmin` رابط مدیریتی است.

<div dir="ltr">

```bash
cp .env.example .env
docker compose up --build -d
docker compose ps
docker compose logs -f web
docker compose exec web bash
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
docker compose exec web python manage.py loaddata initial_data.json
docker compose exec web python manage.py test
docker compose exec web python manage.py compilemessages
```

</div>

`depends_on` با healthcheck منتظر آمادگی DB و Redis می‌ماند. `web` داخل شبکه به hostnameهای `db` و `redis` متصل می‌شود. volume دیتابیس داده را پس از حذف کانتینر نگه می‌دارد. pgAdmin با نام کاربری/رمز تعریف‌شده در env در پورت 5050 باز می‌شود؛ hostname اتصال آن `db` است.

<div dir="ltr">

```bash
docker compose logs db
docker compose logs redis
docker compose logs pgadmin
docker compose exec db pg_isready
docker compose exec redis redis-cli ping
docker compose stop
docker compose down
docker compose down -v
```

</div>

`stop` فقط توقف؛ `down` حذف container و شبکه اما نگهداری volume؛ `down -v` حذف volume و پاک‌شدن دادهٔ PostgreSQL/Redis/pgAdmin. تنها زمانی `-v` بزنید که داده را عمداً دور می‌ریزید. اگر وب بالا نیامد، log وب و سلامت db را بررسی و `.env` را با `.env.example` مقایسه کنید. قبل از production، DEBUG را خاموش، SECRET_KEY و رمزها را تعویض و HTTPS/proxy امن را تنظیم کنید.

</div>
