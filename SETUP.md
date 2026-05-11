# SETUP GUIDE - RAP BAZAAR

## ✅ Complete Setup Instructions

### 🔧 Prerequisites

- **Python 3.8+**
- **PostgreSQL 12+**
- **pip** or **conda**

---

## 📦 Step 1: Install PostgreSQL

### Windows
1. Download from: https://www.postgresql.org/download/windows/
2. Run installer and remember the password for `postgres` user
3. Ensure PostgreSQL service is running

### Mac
```bash
brew install postgresql
brew services start postgresql
```

### Linux
```bash
sudo apt-get install postgresql postgresql-contrib
sudo service postgresql start
```

---

## 🗄️ Step 2: Create Database

```bash
# Connect to PostgreSQL
psql -U postgres

# Run these commands:
CREATE DATABASE rap_presale_db;
CREATE USER rap_user WITH PASSWORD 'secure_password';
ALTER ROLE rap_user SET client_encoding TO 'utf8';
ALTER ROLE rap_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE rap_user SET default_transaction_deferrable TO on;
ALTER ROLE rap_user SET timezone TO 'Asia/Tehran';
GRANT ALL PRIVILEGES ON DATABASE rap_presale_db TO rap_user;
\q
```

---

## 🐍 Step 3: Python Environment

### Windows
```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 📥 Step 4: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Expected packages:
- Django 4.2.11
- djangorestframework 3.14.0
- django-cors-headers 4.0.0
- python-dotenv 1.0.0
- requests 2.31.0
- psycopg2-binary 2.9.9
- PyJWT 2.8.1

---

## ⚙️ Step 5: Configure Environment Variables

1. Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

2. Edit `.env` file:
```ini
SECRET_KEY=your-random-secret-key-here-min-50-chars

DEBUG=True

ALLOWED_HOSTS=127.0.0.1,localhost

# Database Configuration
DATABASE_NAME=rap_presale_db
DATABASE_USER=rap_user
DATABASE_PASSWORD=secure_password
DATABASE_HOST=localhost
DATABASE_PORT=5432

# Zarinpal Configuration
ZARINPAL_MERCHANT_ID=your-merchant-id-or-empty-for-sandbox
ZARINPAL_SANDBOX=True

# Site URL
SITE_URL=http://127.0.0.1:8000

# JWT Configuration (Optional)
JWT_SECRET_KEY=your-jwt-secret-key-here
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24
```

**Generate SECRET_KEY:**
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

---

## 🗄️ Step 6: Database Migrations

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

Expected output:
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, presale, sessions
Running migrations:
  Applying presale.0001_initial... OK
```

---

## 👤 Step 7: Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

Example:
```
Username: admin
Email: admin@example.com
Password: ••••••••
Password (again): ••••••••
Superuser created successfully.
```

---

## 🚀 Step 8: Run Development Server

```bash
python manage.py runserver
```

Expected output:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

---

## 🌐 Access the Application

### Frontend
- **Landing Page**: http://127.0.0.1:8000/
- View form, tracklist, and animations

### Admin Panel
- **Admin**: http://127.0.0.1:8000/admin/
- Username: `admin`
- Password: (what you set)

### API Endpoints
- **Create Order**: `POST /api/orders/create/`
- **Payment Callback**: `GET /payment/callback/`

---

## 🧪 Testing the Payment Flow

### 1. Test Form Submission

Visit http://127.0.0.1:8000/ and fill the form:
- Full Name: علی احمدی
- Email: test@example.com
- Amount: 500000 (minimum)

### 2. Check Admin

Go to http://127.0.0.1:8000/admin/presale/presaleorder/
- See your order with `pending` status
- Check Authority and form validation

### 3. Zarinpal Sandbox

When in sandbox mode (`ZARINPAL_SANDBOX=True`), you can:
- Complete test payments
- Check verification flow
- No real money is charged

---

## 📋 Project Structure

```
rap_presale/
├── README.md                    ← Main documentation
├── SETUP.md                     ← This file
├── requirements.txt             ← Python dependencies
├── manage.py                    ← Django CLI
├── .env                         ← Environment variables (created)
├── .env.example                 ← Environment template
├── .gitignore                   ← Git ignore rules
│
├── config/                      ← Django config
│   ├── settings.py             ← App settings
│   ├── urls.py                 ← Main URLs
│   ├── wsgi.py                 ← WSGI app
│   └── asgi.py                 ← ASGI app
│
├── presale/                     ← Django app
│   ├── models.py               ← PreSaleOrder model
│   ├── views.py                ← API views
│   ├── urls.py                 ← App URLs
│   ├── admin.py                ← Admin config
│   ├── serializers.py          ← DRF serializers
│   ├── services/
│   │   ├── zarinpal.py        ← Zarinpal integration
│   │   └── jwt_utils.py       ← JWT helpers
│
├── templates/presale/
│   ├── index.html              ← Landing page
│   └── payment_result.html     ← Payment result
│
└── static/presale/
    ├── css/style.css           ← Styling
    └── js/app.js               ← Frontend logic
```

---

## 🔒 Security Notes

### Development
- `DEBUG=True` only for development
- `ZARINPAL_SANDBOX=True` for testing

### Production
```ini
DEBUG=False
SECRET_KEY=generate-new-strong-key
ZARINPAL_SANDBOX=False
ZARINPAL_MERCHANT_ID=your-real-merchant-id
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

---

## 🐛 Troubleshooting

### Error: "Could not connect to database"

```bash
# Check PostgreSQL is running
# Windows: Task Manager → look for postgres.exe
# Mac/Linux: ps aux | grep postgres

# Test connection
psql -U rap_user -d rap_presale_db -h localhost
```

### Error: "Module not found"

```bash
# Verify venv is activated
which python  # Should show venv path

# Reinstall requirements
pip install -r requirements.txt --force-reinstall
```

### Error: "Migration conflicts"

```bash
# Fresh migrations
python manage.py migrate presale zero
python manage.py makemigrations presale
python manage.py migrate
```

### Error: "Static files not loading"

```bash
python manage.py collectstatic --clear --noinput
```

---

## 📞 Zarinpal Integration

### Get Merchant ID

1. Visit: https://panel.zarinpal.com/
2. Register and login
3. Go to: Settings → API Keys
4. Copy Merchant ID to `.env`

### Test Card (Sandbox)

- Card: `6104337519041234`
- Expiry: `12/30`
- CVV: `123`
- Password: `000000` (any)

---

## 🎯 Next Steps

### For Frontend Developers
- Customize colors and fonts in `static/presale/css/style.css`
- Add more JavaScript effects in `static/presale/js/app.js`
- Modify templates in `templates/presale/`

### For Backend Developers
- Implement JWT auth with `presale/services/jwt_utils.py`
- Add email notifications (Celery)
- Implement webhooks for Zarinpal
- Add order tracking system

### For DevOps
- Deploy with Gunicorn
- Use Nginx as reverse proxy
- Setup SSL with Let's Encrypt
- Configure PostgreSQL backups

---

## 📚 Useful Commands

```bash
# Check Django setup
python manage.py check

# Create superuser
python manage.py createsuperuser

# View database schema
python manage.py dbshell

# Create new app
python manage.py startapp myapp

# Run tests (when added)
python manage.py test

# Clear database
python manage.py flush

# Shell (interactive)
python manage.py shell
```

---

## 🎉 You're Ready!

Your RAP BAZAAR pre-sale system is now:
- ✅ Database configured
- ✅ Backend running
- ✅ Admin panel accessible
- ✅ Frontend ready
- ✅ Zarinpal integrated (sandbox)

Start customizing and good luck! 🎤🔥

---

**Questions?** Check `README.md` for more details.
