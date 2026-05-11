"""
Quick Start Script for RAP BAZAAR
Run this to test basic functionality
"""

import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from presale.models import PreSaleOrder
from django.contrib.auth.models import User

print("=" * 60)
print("RAP BAZAAR - Quick Diagnostics")
print("=" * 60)

# Check database connection
try:
    from django.db import connection
    connection.ensure_connection()
    print("✓ Database connection: OK")
except Exception as e:
    print(f"✗ Database connection: FAILED - {str(e)}")
    exit(1)

# Check PreSaleOrder model
try:
    count = PreSaleOrder.objects.count()
    print(f"✓ PreSaleOrder model: OK (Count: {count})")
except Exception as e:
    print(f"✗ PreSaleOrder model: FAILED - {str(e)}")

# Check superuser
try:
    superusers = User.objects.filter(is_superuser=True).count()
    if superusers > 0:
        print(f"✓ Superuser: OK (Count: {superusers})")
    else:
        print("⚠ Superuser: Not found. Run: python manage.py createsuperuser")
except Exception as e:
    print(f"✗ Superuser check: FAILED - {str(e)}")

# Check environment variables
from django.conf import settings

print("\n" + "=" * 60)
print("Environment Configuration")
print("=" * 60)

print(f"DEBUG: {settings.DEBUG}")
print(f"ALLOWED_HOSTS: {settings.ALLOWED_HOSTS}")
print(f"SITE_URL: {settings.SITE_URL}")
print(f"ZARINPAL_SANDBOX: {settings.ZARINPAL_SANDBOX}")
print(f"ZARINPAL_MERCHANT_ID: {'SET' if settings.ZARINPAL_MERCHANT_ID else 'NOT SET'}")

print("\n" + "=" * 60)
print("Ready to start development!")
print("=" * 60)
print("\n🚀 Run: python manage.py runserver")
print("📱 Visit: http://127.0.0.1:8000/")
print("🔐 Admin: http://127.0.0.1:8000/admin/")
print("\n" + "=" * 60)
