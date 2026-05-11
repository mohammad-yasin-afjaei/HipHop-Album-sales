# RAP BAZAAR - Docker Deployment

## 🐳 Docker Setup

پروژه اکنون با Docker مجهز است. می‌توانید آن را در هر جایی اجرا کنید.

---

## 📋 Requirements

- **Docker** 20.10+
- **Docker Compose** 2.0+

### Install Docker

**Windows/Mac:**
- Download: https://www.docker.com/products/docker-desktop

**Linux:**
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
```

---

## 🚀 Quick Start

### 1. Clone/Navigate to Project

```bash
cd d:\album
```

### 2. Create .env File

```bash
cp .env.example .env
```

Edit `.env`:
```ini
DEBUG=True
SECRET_KEY=your-secret-key-here

DATABASE_NAME=rap_presale_db
DATABASE_USER=rap_user
DATABASE_PASSWORD=postgres

ZARINPAL_MERCHANT_ID=your-merchant-id
ZARINPAL_SANDBOX=True

SITE_URL=http://localhost:8000
```

### 3. Build and Run

```bash
# Build images
docker-compose build

# Start services
docker-compose up -d
```

### 4. Apply Migrations

```bash
docker-compose exec web python manage.py migrate
```

### 5. Create Superuser

```bash
docker-compose exec web python manage.py createsuperuser
```

### 6. Access Application

- **Frontend**: http://localhost:8000/
- **Admin**: http://localhost:8000/admin/
- **API**: http://localhost:8000/api/orders/create/

---

## 📁 Services

### PostgreSQL (db)
- **Container**: rap_bazaar_db
- **Port**: 5432
- **Volume**: postgres_data (persistent)

### Django (web)
- **Container**: rap_bazaar_app
- **Port**: 8000
- **Auto-runs migrations on start**

### Nginx (nginx)
- **Container**: rap_bazaar_nginx
- **Port**: 80
- **Static files served**

---

## 🔧 Common Commands

### View Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f web
docker-compose logs -f db
```

### Execute Commands

```bash
# Django shell
docker-compose exec web python manage.py shell

# Create migrations
docker-compose exec web python manage.py makemigrations

# Collect static files
docker-compose exec web python manage.py collectstatic --noinput

# Bash access
docker-compose exec web bash
```

### Stop/Restart

```bash
# Stop all
docker-compose down

# Stop and remove volumes (WARNING: deletes data)
docker-compose down -v

# Restart
docker-compose restart

# Rebuild
docker-compose up --build
```

---

## 🔒 Production Deployment

### 1. Update .env

```ini
DEBUG=False
SECRET_KEY=generate-new-production-key
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
ZARINPAL_SANDBOX=False
ZARINPAL_MERCHANT_ID=your-real-merchant-id
SITE_URL=https://yourdomain.com
```

### 2. Use Production Docker Compose

```bash
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

### 3. Enable HTTPS

```bash
# Install Certbot
docker-compose exec nginx apt-get update && apt-get install -y certbot python3-certbot-nginx

# Get certificate
docker-compose exec nginx certbot certonly --webroot -w /app/staticfiles -d yourdomain.com
```

---

## 📊 Database Backup

```bash
# Backup
docker-compose exec db pg_dump -U rap_user rap_presale_db > backup.sql

# Restore
docker-compose exec -T db psql -U rap_user rap_presale_db < backup.sql
```

---

## 🐛 Troubleshooting

### Database Connection Error

```bash
# Check if db is healthy
docker-compose ps

# Restart database
docker-compose restart db

# Check logs
docker-compose logs db
```

### Port Already in Use

```bash
# Find process using port
lsof -i :8000  # Mac/Linux
netstat -ano | findstr :8000  # Windows

# Change port in docker-compose.yml
# Change "8000:8000" to "8001:8000"
```

### Static Files Not Loading

```bash
# Collect static files
docker-compose exec web python manage.py collectstatic --noinput

# Restart nginx
docker-compose restart nginx
```

### Database Migrations Failed

```bash
# View logs
docker-compose logs web

# Manual migration
docker-compose exec web python manage.py migrate presale
```

---

## 📈 Scaling

### Increase Workers

Edit `docker-compose.yml`, in `web` service command:
```yaml
--workers 8  # Increase from 4
```

### Use Multiple Web Instances

```yaml
web1:
  # ... same as web
  
web2:
  # ... same as web
  ports:
    - "8001:8000"
    
# Then use Nginx to load balance
```

---

## 🔄 Development vs Production

### Development
```bash
docker-compose up
# Uses DEBUG=True
# Auto-reload enabled
# Exposed ports
```

### Production
```bash
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
# Uses DEBUG=False
# Optimized images
# SSL/HTTPS
```

---

## 📝 Docker Files

- **Dockerfile** - Django app image
- **docker-compose.yml** - Services orchestration
- **.dockerignore** - Files to exclude
- **nginx.conf** - Nginx configuration
- **init-db.sql** - Database initialization

---

## 🎯 Useful Resources

- Docker Docs: https://docs.docker.com/
- Docker Compose: https://docs.docker.com/compose/
- Docker Hub: https://hub.docker.com/

---

## ✅ Verification

```bash
# Check services status
docker-compose ps

# Check network
docker network ls

# Check volumes
docker volume ls

# Health check
curl http://localhost:8000/admin/
```

---

**پروژه شما اکنون با Docker آماده است!** 🐳🚀
