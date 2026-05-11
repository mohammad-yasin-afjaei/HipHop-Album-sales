# 🐳 Docker - سریع شروع کنید

## ✅ پیش‌نیازها

- Docker Desktop نصب شده
- 5 دقیقه وقت

## 🚀 شروع در 5 مرحله

### 1️⃣ فایل محیط

```powershell
# Windows
copy .env.docker.example .env

# یا دستی .env را بسازید با:
copy .env.example .env
```

### 2️⃣ ساخت و اجرا

```powershell
docker-compose build
docker-compose up -d
```

### 3️⃣ انتظار برای Database

```powershell
# منتظر بمانید تا پیام "rap_presale_db" یا "db container started" ببینید
docker-compose logs db
```

### 4️⃣ Migration

```powershell
docker-compose exec web python manage.py createsuperuser
```

پاسخ دهید:
- Username: `admin`
- Email: `admin@example.com`
- Password: `your-password`

### 5️⃣ باز کن!

```
🌐 Frontend:    http://localhost:8000/
📋 Admin:       http://localhost:8000/admin/
🔌 API:         http://localhost:8000/api/orders/create/
```

---

## ⚡ دستورات مهم

```powershell
# مشاهده وضعیت
docker-compose ps

# دیدن لاگ‌ها
docker-compose logs -f web
docker-compose logs -f db

# متوقف کردن
docker-compose down

# بازرو کردن
docker-compose restart web

# ورود به Django shell
docker-compose exec web python manage.py shell

# ورود به Bash
docker-compose exec web bash
```

---

## 🆘 مشکلات

### ❌ "Connection refused"

```powershell
docker-compose restart db
docker-compose logs db
```

### ❌ "Port already in use"

تغییر port در `docker-compose.yml`:
```yaml
ports:
  - "8001:8000"  # از 8000 به 8001
```

### ❌ "Static files not loading"

```powershell
docker-compose exec web python manage.py collectstatic --noinput
docker-compose restart nginx
```

---

## 🎯 تالار شامل نشانی‌های ساختار

```
http://localhost:8000/
├── Landing Page (RTL)
├── Form (Name, Email, Amount)
├── Tracklist
└── Effects

http://localhost:8000/admin/
├── Orders Management
├── Search by Email/Authority
└── Status Tracking
```

---

## 📦 فایل‌های Docker

| فایل | توضیح |
|------|-------|
| `Dockerfile` | ایمیج Django |
| `docker-compose.yml` | Services (DB, Web, Nginx) |
| `nginx.conf` | Nginx config |
| `.dockerignore` | چه چیز حذف شود |

---

## ✨ اگر همه چیز درست باشد

```
✅ PostgreSQL: Running
✅ Django: Running
✅ Nginx: Running
✅ Static files: Loaded
✅ Database: Migrated
```

---

**اسلام علیکم! پروژه اکنون در Docker راه افتاده است.** 🚀

برای سوالات بیشتر: `docker-compose logs -f`
