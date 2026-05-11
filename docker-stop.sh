#!/bin/bash
# Docker stop and cleanup script

echo "🛑 Stopping RAP BAZAAR services..."

docker-compose down

echo "✅ Services stopped"
echo ""
echo "📦 To remove volumes (database): docker-compose down -v"
echo "🗑️  To remove images: docker image prune -f"
