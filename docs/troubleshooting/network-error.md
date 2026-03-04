# Troubleshooting Network Error

If you're seeing a "Network Error" when trying to register or login, follow these steps:

## 1. Check if Backend is Running

```bash
cd docker
docker compose ps
```

You should see the `cloudguardian-backend` container running. If not, start it:

```bash
docker compose up -d backend
```

## 2. Check Backend Health

```bash
curl http://localhost:8000/health
```

You should see a JSON response with `"status": "healthy"`. If not, check the backend logs:

```bash
docker compose logs backend
```

## 3. Check Backend Logs for Errors

```bash
docker compose logs -f backend
```

Look for any errors, especially:
- Database connection errors
- Port binding errors
- Import/module errors

## 4. Verify API URL Configuration

The frontend is configured to use `http://localhost:8000` by default. If you're running in Docker:

- **From browser**: The browser makes API calls, so `http://localhost:8000` should work if the backend is exposed on that port
- **From Docker container**: If the frontend container needs to call the backend, use `http://backend:8000` (container name)

## 5. Check CORS Configuration

The backend should allow requests from `http://localhost:3000`. Check `backend/app/core/config.py`:

```python
CORS_ORIGINS: List[str] = [
    "http://localhost:3000",
    "http://localhost:3001",
    "http://127.0.0.1:3000",
]
```

## 6. Restart All Services

If the backend was recently added or updated:

```bash
cd docker
docker compose down
docker compose up -d --build
```

## 7. Check Database Connection

The backend needs PostgreSQL to be running:

```bash
docker compose ps postgres
```

If PostgreSQL isn't running:

```bash
docker compose up -d postgres
```

Wait for it to be healthy, then start the backend.

## 8. Verify Ports Are Not Blocked

Make sure ports 8000 (backend) and 3000 (frontend) are not in use:

```bash
# Check if port 8000 is in use
lsof -i :8000

# Check if port 3000 is in use
lsof -i :3000
```

## 9. Check Browser Console

Open your browser's developer console (F12) and check:
- Network tab for failed requests
- Console for CORS errors
- The exact error message

## Common Solutions

### Backend Not Starting
- Check Python version (needs 3.11 or 3.12)
- Check if all dependencies are installed
- Check database connection string

### CORS Errors
- Add your frontend URL to `CORS_ORIGINS` in backend config
- Restart the backend after changing CORS settings

### Database Connection Errors
- Ensure PostgreSQL container is running and healthy
- Check `DATABASE_URL` environment variable
- Verify database credentials match in docker-compose.yml

### Port Already in Use
- Stop the service using the port
- Or change the port in docker-compose.yml

## Quick Fix

Try this sequence:

```bash
cd docker
docker compose down
docker compose up -d
docker compose logs -f backend
```

Then try registering again and check the logs for any errors.

