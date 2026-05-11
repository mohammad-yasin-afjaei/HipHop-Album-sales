# PowerShell Docker Startup Script for Windows

Write-Host "🐳 RAP BAZAAR - Docker Startup" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

# Check Docker
Write-Host "Checking Docker..." -ForegroundColor Yellow
$dockerCheck = docker --version
if ($?) {
    Write-Host "✅ Docker: $dockerCheck" -ForegroundColor Green
} else {
    Write-Host "❌ Docker not installed!" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Check .env
Write-Host "Checking environment file..." -ForegroundColor Yellow
if (Test-Path ".env") {
    Write-Host "✅ .env file found" -ForegroundColor Green
} else {
    Write-Host "⚠️  .env file not found, creating from .env.docker.example..." -ForegroundColor Yellow
    if (Test-Path ".env.docker.example") {
        Copy-Item ".env.docker.example" ".env"
        Write-Host "✅ .env created from template" -ForegroundColor Green
    } else {
        Write-Host "❌ .env.docker.example not found!" -ForegroundColor Red
        exit 1
    }
}

Write-Host ""

# Build
Write-Host "Building Docker images..." -ForegroundColor Yellow
docker-compose build
if ($?) {
    Write-Host "✅ Build successful" -ForegroundColor Green
} else {
    Write-Host "❌ Build failed!" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Start
Write-Host "Starting services..." -ForegroundColor Yellow
docker-compose up -d
if ($?) {
    Write-Host "✅ Services started" -ForegroundColor Green
} else {
    Write-Host "❌ Failed to start services!" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Wait for database
Write-Host "Waiting for database to be ready..." -ForegroundColor Yellow
Start-Sleep -Seconds 10

# Show status
Write-Host "Services status:" -ForegroundColor Cyan
docker-compose ps

Write-Host ""

# Summary
Write-Host "================================" -ForegroundColor Cyan
Write-Host "✅ Deployment successful!" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "📍 Access points:" -ForegroundColor Yellow
Write-Host "  🌐 Frontend: http://localhost:8000/" -ForegroundColor Cyan
Write-Host "  📋 Admin:    http://localhost:8000/admin/" -ForegroundColor Cyan
Write-Host "  🔌 API:      http://localhost:8000/api/orders/create/" -ForegroundColor Cyan
Write-Host ""
Write-Host "📝 First time? Run:" -ForegroundColor Yellow
Write-Host "  docker-compose exec web python manage.py createsuperuser" -ForegroundColor White
Write-Host ""
Write-Host "📋 View logs:" -ForegroundColor Yellow
Write-Host "  docker-compose logs -f" -ForegroundColor White
Write-Host ""
