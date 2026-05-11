# RAP BAZAAR - Pre-Sale Album Management System

یک سیستم پیش‌فروش آلبوم رپ مستقل با Django، PostgreSQL، و اتصال به درگاه پرداخت زرین‌پال.

## ویژگی‌ها

- **UI تیره و پرانرژی** با رنگ‌های نئون (قرمز، بنفش، سبز)
- **فارسی/RTL** - تمام رابط کاربری فارسی است
- **فرم پیش‌فروش ساده** - فقط نام، ایمیل و مبلغ حمایت
- **حداقل مبلغ** - ۵۰۰٬۰۰۰ تومان
- **اتصال زرین‌پال** - درگاه پرداخت ایرانی استاندارد
- **Sandbox Support** - قابلیت تست در محیط sandbox
- **Admin Panel** - مدیریت سفارش‌ها در پنل Django
- **JWT Ready** - ساختار آماده برای JWT authentication

## نصب و راه‌اندازی

### 1. Prerequisites

- Python 3.8 یا بالاتر
- PostgreSQL
- pip یا poetry

### 2. کلون یا دانلود پروژه

```bash
cd rap_presale
```

### 3. ایجاد محیط مجازی

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 4. نصب وابستگی‌ها

```bash
pip install -r requirements.txt
```

### 5. تنظیم Database

ابتدا PostgreSQL را نصب کنید و یک database جدید بسازید:

```sql
CREATE DATABASE rap_presale_db;
CREATE USER rap_user WITH PASSWORD 'your_password';
ALTER ROLE rap_user SET client_encoding TO 'utf8';
ALTER ROLE rap_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE rap_user SET default_transaction_deferrable TO on;
ALTER ROLE rap_user SET timezone TO 'Asia/Tehran';
GRANT ALL PRIVILEGES ON DATABASE rap_presale_db TO rap_user;
```

### 6. تنظیم متغیرهای محیط

`.env` فایل را از `.env.example` کپی کنید:

```bash
cp .env.example .env
```

سپس تمام مقادیر را تکمیل کنید:

```
SECRET_KEY=your-django-secret-key-here
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

DATABASE_NAME=rap_presale_db
DATABASE_USER=rap_user
DATABASE_PASSWORD=your_password
DATABASE_HOST=localhost
DATABASE_PORT=5432

ZARINPAL_MERCHANT_ID=your-merchant-id
ZARINPAL_SANDBOX=True

SITE_URL=http://127.0.0.1:8000
```

### 7. Migration

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. ایجاد Superuser

```bash
python manage.py createsuperuser
```

### 9. اجرای سرور

```bash
python manage.py runserver
```

سپس به آدرس `http://127.0.0.1:8000` بروید.

## استفاده

### صفحه اصلی

```
http://127.0.0.1:8000/
```

- نمایش فرم پیش‌فروش
- نمایش ترک‌لیست
- افکت‌های هنری و انیمیشن

### API Endpoint

#### ایجاد سفارش

```
POST /api/orders/create/
Content-Type: application/json
X-CSRFToken: [csrf_token]

{
    "full_name": "علی احمدی",
    "email": "ali@example.com",
    "amount": 500000
}

Response (200):
{
    "ok": true,
    "order_id": 1,
    "payment_url": "https://www.zarinpal.com/pg/StartPay/...",
    "status": "pending"
}

Response (400):
{
    "ok": false,
    "error": "حداقل مبلغ ۵۰۰٬۰۰۰ تومان است."
}
```

#### Callback پرداخت

```
GET /payment/callback/?Status=OK&Authority=000000000000000000000000000000000000
```

پس از تایید پرداخت در زرین‌پال، صارف به این صفحه منتقل می‌شود.

### Admin Panel

```
http://127.0.0.1:8000/admin/
```

- مشاهده و مدیریت سفارش‌ها
- فیلتر بر اساس وضعیت و تاریخ
- جستجو بر اساس نام، ایمیل، Authority

## ساختار پروژه

```
rap_presale/
├── manage.py                    # Django management
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables template
├── README.md                    # This file
│
├── config/                      # Django configuration
│   ├── __init__.py
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Main URL routing
│   ├── wsgi.py                 # WSGI application
│   └── asgi.py                 # ASGI application
│
├── presale/                     # Main app
│   ├── __init__.py
│   ├── apps.py                 # App configuration
│   ├── models.py               # PreSaleOrder model
│   ├── views.py                # Views and API endpoints
│   ├── serializers.py          # DRF serializers
│   ├── urls.py                 # App URL routing
│   ├── admin.py                # Django admin configuration
│   │
│   └── services/
│       ├── __init__.py
│       └── zarinpal.py         # Zarinpal payment service
│
├── templates/                   # HTML templates
│   └── presale/
│       ├── index.html          # Landing page
│       └── payment_result.html # Payment result page
│
└── static/                      # Static files
    └── presale/
        ├── css/
        │   └── style.css       # Main stylesheet
        └── js/
            └── app.js          # Frontend JavaScript
```

## مدل‌ها

### PreSaleOrder

```python
class PreSaleOrder(models.Model):
    full_name      # CharField - نام کامل مشتری
    email          # EmailField - ایمیل مشتری
    amount         # PositiveIntegerField - مبلغ (تومان)
    status         # CharField - pending/paid/failed/canceled
    authority      # CharField - Authority از زرین‌پال
    ref_id         # CharField - Reference ID از زرین‌پال
    created_at     # DateTimeField - تاریخ ایجاد
    updated_at     # DateTimeField - تاریخ آپدیت
```

## جریان پرداخت

```
1. کاربر فرم را پر می‌کند
   ↓
2. JavaScript اطلاعات را validate می‌کند
   ↓
3. POST به /api/orders/create/
   ↓
4. Backend PreSaleOrder را ایجاد می‌کند
   ↓
5. Zarinpal Service درخواست پرداخت می‌دهد
   ↓
6. Authority بازگشت داده می‌شود
   ↓
7. کاربر به لینک پرداخت زرین‌پال منتقل می‌شود
   ↓
8. پرداخت انجام می‌شود
   ↓
9. زرین‌پال کاربر را به /payment/callback/ منتقل می‌کند
   ↓
10. Backend با verify_payment تایید می‌کند
    ↓
11. Status به "paid" تغییر می‌کند
```

## Zarinpal Integration

### Sandbox Mode

برای تست:

```
ZARINPAL_SANDBOX=True
ZARINPAL_MERCHANT_ID=XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX
```

### Production Mode

برای اجرای واقعی:

```
ZARINPAL_SANDBOX=False
ZARINPAL_MERCHANT_ID=your-real-merchant-id
```

### API Version

استفاده می‌کنیم از: **Zarinpal API v4**

- Request: `https://api.zarinpal.com/pg/v4/payment/request.json`
- Verify: `https://api.zarinpal.com/pg/v4/payment/verify.json`
- Start Pay: `https://www.zarinpal.com/pg/StartPay/{authority}`

### Note on Currency

مقادیر `amount` به **تومان** است. اگر Zarinpal Merchant Panel شما به ریال عمل می‌کند، تبدیل انجام دهید:

```python
# در zarinpal.py
amount_in_rials = order.amount * 10
```

## Development

### Create Migrations

```bash
python manage.py makemigrations presale
```

### Run Tests (آینده)

```bash
python manage.py test presale
```

### Static Files Collection

```bash
python manage.py collectstatic --noinput
```

## Production Deployment

### 1. تغییرات امنیتی

```
DEBUG=False
SECRET_KEY=your-production-secret-key
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

### 2. Database

PostgreSQL (قبلاً تنظیم کردید)

### 3. Static Files

```bash
python manage.py collectstatic
```

### 4. Web Server

Gunicorn + Nginx توصیه می‌شود.

```bash
pip install gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

### 5. HTTPS

از Let's Encrypt استفاده کنید.

## JWT Authentication (آینده)

پروژه برای اضافه کردن JWT Authentication آماده است. کافی است:

```bash
pip install djangorestframework-simplejwt
```

سپس در `settings.py`:

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
}
```

## Troubleshooting

### 1. "ماژول config یافت نشد"

مطمئن شوید `manage.py` درست کانفیگ شده:

```bash
python manage.py check
```

### 2. Database Connection Error

PostgreSQL را شروع کنید و credentials تأیید کنید:

```bash
psql -U postgres
```

### 3. Static Files Not Loading

```bash
python manage.py collectstatic --clear --noinput
```

### 4. CSRF Token Error

مطمئن شوید `csrf_token` به درستی ارسال می‌شود:

```javascript
headers: {
    'X-CSRFToken': csrftoken
}
```

## Support

برای مشاکل و سوالات:

1. GitHub Issues را بررسی کنید
2. با تیم تماس بگیرید

## License

MIT License

---

**آپدیت آخر:** May 10, 2026

**نسخه:** 1.0.0

**ساخته شده با ❤️ برای صنعت موسیقی مستقل ایران**
