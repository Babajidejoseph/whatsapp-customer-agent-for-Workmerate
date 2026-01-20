# Start server with correct environment variable
$env:OPENAI_API_KEY="sk-mhOCLLmm0o8AcVr-kkVp9g"
$env:OPENAI_BASE_URL="http://app.ai-grid.io:4000/v1"

Write-Host "Environment variables set:"
Write-Host "OPENAI_API_KEY: $($env:OPENAI_API_KEY.Substring(0,10))..."
Write-Host "OPENAI_BASE_URL: $env:OPENAI_BASE_URL"
Write-Host ""
Write-Host "Starting server..."

uvicorn app.main:app --reload --port 8000
