#!/bin/bash
# Docker startup script for production

set -e

echo "🚀 Starting RAP BAZAAR production deployment..."

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}1. Building images...${NC}"
docker-compose build

echo -e "${BLUE}2. Starting services...${NC}"
docker-compose up -d

echo -e "${BLUE}3. Waiting for database...${NC}"
sleep 10

echo -e "${BLUE}4. Running migrations...${NC}"
docker-compose exec -T web python manage.py migrate

echo -e "${BLUE}5. Collecting static files...${NC}"
docker-compose exec -T web python manage.py collectstatic --noinput

echo -e "${BLUE}6. Creating superuser (optional)...${NC}"
docker-compose exec web python manage.py createsuperuser --noinput || true

echo -e "${GREEN}✅ Deployment complete!${NC}"
echo ""
echo -e "${BLUE}Services:${NC}"
docker-compose ps

echo ""
echo -e "${YELLOW}📝 Next steps:${NC}"
echo "1. Frontend: http://localhost"
echo "2. Admin: http://localhost/admin"
echo "3. API: http://localhost/api/orders/create/"
echo ""
echo "📋 Check logs: docker-compose logs -f"
