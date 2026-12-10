# Kimizon AI

A cross-device AI assistant starter built with a React/Vite PWA frontend and FastAPI backend.

## What works now
- Responsive chat interface for phones, tablets and computers.
- FastAPI chat endpoint with a safe demo response.
- Image/video generation request endpoints with clear provider-not-configured responses.
- Health check and environment-based configuration.
- Installable PWA foundation.

## Important
This is a working foundation, not a finished AGI. Real image/video generation and advanced chat require model providers or GPUs and configured credentials. Never put secret API keys in the frontend.

## Run locally
Requirements: Python 3.10+ and Node.js 20+.

### Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```
API: http://127.0.0.1:8000
Docs: http://127.0.0.1:8000/docs

### Frontend
Open a second terminal:
```bash
cd frontend
npm install
cp .env.example .env
npm run dev -- --host 0.0.0.0
```
Open the URL printed by Vite. Set `VITE_API_URL` to your backend URL if needed.

## Android, iPhone and desktop
The responsive web app can run in modern browsers. To install it, deploy it over HTTPS and use the browser's **Add to Home Screen / Install** option. A later Expo app can provide native app-store builds.

## Configure AI providers
Set server-side environment variables in `backend/.env`. The current endpoints intentionally return `501` for image/video generation until a provider adapter is implemented and credentials are configured. Do not expose provider secrets in `frontend/.env`.

## Suggested next milestones
1. Connect a real chat model through a server-side provider adapter.
2. Connect image generation and secure image storage.
3. Connect a video-generation provider and job-status polling.
4. Add authentication, user accounts, quotas and billing.
5. Build the Expo mobile client.
6. Train and evaluate small in-house models using PyTorch and properly licensed datasets.
