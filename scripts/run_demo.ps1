$ErrorActionPreference = "Stop"
if (!(Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "Created .env. Add GEMINI_API_KEY before analyzing."
}
if (!(Test-Path ".venv")) {
    python -m venv .venv
}
& .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Write-Host "Starting API at http://127.0.0.1:8000"
uvicorn app.main:app --reload
