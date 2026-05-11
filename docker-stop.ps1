# PowerShell Docker Stop Script for Windows

Write-Host "🛑 RAP BAZAAR - Docker Shutdown" -ForegroundColor Red
Write-Host "================================" -ForegroundColor Red
Write-Host ""

Write-Host "Stopping services..." -ForegroundColor Yellow
docker-compose down

if ($?) {
    Write-Host "✅ Services stopped" -ForegroundColor Green
    Write-Host ""
    Write-Host "================================" -ForegroundColor Red
    Write-Host "To remove database: docker-compose down -v" -ForegroundColor Yellow
    Write-Host "To remove images: docker image prune -f" -ForegroundColor Yellow
    Write-Host "================================" -ForegroundColor Red
} else {
    Write-Host "❌ Failed to stop services!" -ForegroundColor Red
    exit 1
}
