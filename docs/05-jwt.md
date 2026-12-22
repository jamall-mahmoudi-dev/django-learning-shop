<div dir="rtl" align="right">

# JWT، نشست و امنیت

Authentication پاسخ می‌دهد «کاربر کیست؟» و Authorization می‌پرسد «چه کاری اجازه دارد؟». صفحات Django پس از ورود یک session در سرور و cookie شناسهٔ نشست در مرورگر دارند. API می‌تواند token را در هر درخواست بفرستد. این پروژه session را برای قالب‌های server-rendered و JWT را برای REST API نگه می‌دارد.

JWT رشته‌ای امضاشده با سه بخش Base64URL است: Header نوع/الگوریتم، Payload ادعاهایی مانند شناسه و انقضا، Signature برای تشخیص دستکاری. payload رمزگذاری نشده و هر کسی می‌تواند آن را بخواند؛ اطلاعات محرمانه در آن نگذارید. Access token کوتاه‌عمر (۱۵ دقیقه) است. Refresh token (۷ روز) access تازه می‌گیرد و باید با احتیاط بیشتری نگهداری شود.

<div dir="ltr">

```text
کاربر --نام و رمز--> API --اعتبارسنجی--> access + refresh
Client --Authorization: Bearer ACCESS--> endpoint محافظت‌شده --> JSON
```

</div>

<div dir="ltr">

```bash
curl -X POST http://localhost:8000/api/v1/auth/token/ -H 'Content-Type: application/json' -d '{"username":"student","password":"..."}'
curl -X POST http://localhost:8000/api/v1/auth/token/refresh/ -H 'Content-Type: application/json' -d '{"refresh":"REFRESH_TOKEN"}'
curl http://localhost:8000/api/v1/auth/me/ -H 'Authorization: Bearer ACCESS_TOKEN'
```

</div>

رمز با `create_user` و هش استاندارد Django ذخیره می‌شود. در مرورگر token را در localStorage نگذارید مگر آگاهانه ریسک XSS را پذیرفته باشید؛ cookie امن HttpOnly/SameSite یا نگهداری امن پلتفرم را ارزیابی کنید. در production از HTTPS، کلیدهای محیطی و مجوز حداقلی استفاده کنید. CORS می‌گوید مرورگر چه origin-هایی را فراخوانی کنند؛ این احراز هویت نیست و مجوز منبع را جایگزین نمی‌کند.

</div>
