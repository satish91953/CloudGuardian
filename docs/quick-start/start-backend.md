# Starting the Backend

If you see the error "Cannot connect to backend API. Please ensure the backend is running at http://localhost:8000", follow these steps:

## Quick Start

### Option 1: Start All Services (Recommended)

From the project root:

```bash
cd docker
docker compose -f docker-compose.yml up -d
```

This will start:
- PostgreSQL database
- Chroma vector database  
- Backend API
- Frontend

### Option 2: Start Only Backend

If other services are already running:

```bash
cd docker
docker compose -f docker-compose.yml up -d backend
```

## Verify Backend is Running

### Check Container Status

```bash
cd docker
docker compose -f docker-compose.yml ps
```

You should see `cloudguardian-backend` with status "Up" and health status "healthy".

### Check Backend Health

Open in your browser or use curl:

```bash
curl http://localhost:8000/health
```

You should see:
```json
{
  "status": "healthy",
  "service": "cloudguardian-api",
  "version": "1.0.0"
}
```

### Check Backend Logs

```bash
cd docker
docker compose -f docker-compose.yml logs -f backend
```

Look for:
- "Starting CloudGuardian API..."
- "Database tables created"
- "Application startup complete"
- Any error messages

## Common Issues

### Backend Container Not Starting

1. **Check if port 8000 is already in use:**
   ```bash
   lsof -i :8000
   ```
   If something is using it, stop that service or change the port in `docker-compose.yml`.

2. **Check database connection:**
   ```bash
   docker compose -f docker-compose.yml ps postgres
   ```
   PostgreSQL must be running before the backend can start.

3. **View detailed error logs:**
   ```bash
   docker compose -f docker-compose.yml logs backend
   ```

### Backend Starts But Health Check Fails

1. **Wait a few seconds** - the backend needs time to initialize
2. **Check if database is accessible** from the backend container
3. **Verify environment variables** are set correctly

### CORS Errors

If you see CORS errors in the browser console, make sure:
- Frontend URL is in `CORS_ORIGINS` in `backend/app/core/config.py`
- Backend is restarted after changing CORS settings

## Restart Backend

If you need to restart the backend:

```bash
cd docker
docker compose -f docker-compose.yml restart backend
```

Or rebuild and restart:

```bash
cd docker
docker compose -f docker-compose.yml up -d --build backend
```

## Full Service Restart

To restart everything:

```bash
cd docker
docker compose -f docker-compose.yml down
docker compose -f docker-compose.yml up -d
```

## Next Steps

Once the backend is running:
1. Verify health endpoint: `http://localhost:8000/health`
2. Try logging in again at `http://localhost:3000/login`
3. If you haven't created a user yet, use the registration form or the admin script

