# Backend Container Unhealthy

If the backend container shows as "unhealthy" but is running, follow these steps:

## Check Backend Logs

```bash
cd docker
docker compose -f docker-compose.yml logs backend
```

Or for real-time logs:
```bash
docker compose -f docker-compose.yml logs -f backend
```

## Common Issues

### 1. Health Check Failing

The health check uses `curl` which might not be installed in the container. Check if curl is available:

```bash
docker compose -f docker-compose.yml exec backend which curl
```

If curl is not found, we need to install it or change the health check.

### 2. Backend Not Starting Properly

Check for startup errors in the logs:
- Database connection errors
- Import errors
- Port binding errors
- Missing dependencies

### 3. Port Already in Use

Check if port 8000 is already in use:
```bash
lsof -i :8000
```

### 4. Database Connection Issues

The backend depends on PostgreSQL. Verify:
```bash
docker compose -f docker-compose.yml ps postgres
```

PostgreSQL should be "healthy" before the backend can start properly.

## Quick Fixes

### Option 1: Restart Backend

```bash
cd docker
docker compose -f docker-compose.yml restart backend
```

### Option 2: Rebuild and Restart

```bash
cd docker
docker compose -f docker-compose.yml up -d --build backend
```

### Option 3: Check if Backend is Actually Working

Even if marked unhealthy, the backend might still work. Try:
```bash
curl http://localhost:8000/health
```

Or open `http://localhost:8000/health` in your browser.

### Option 4: Fix Health Check

If the health check is the issue, you can temporarily disable it or fix it. The health check in `docker-compose.yml` uses:

```yaml
healthcheck:
  test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
```

If `curl` is not available, we can:
1. Install curl in the Dockerfile
2. Use Python to check health instead
3. Use `wget` if available

## Check What's Actually Wrong

Run these commands to diagnose:

```bash
# Check if backend is listening on port 8000
docker compose -f docker-compose.yml exec backend netstat -tlnp | grep 8000

# Check backend process
docker compose -f docker-compose.yml exec backend ps aux | grep uvicorn

# Test health endpoint from inside container
docker compose -f docker-compose.yml exec backend curl http://localhost:8000/health

# Check environment variables
docker compose -f docker-compose.yml exec backend env | grep -E "DATABASE|OLLAMA|CHROMA"
```

## Manual Health Check Fix

If curl is missing, we can update the Dockerfile to install it, or change the health check to use Python:

```yaml
healthcheck:
  test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"]
  interval: 30s
  timeout: 10s
  retries: 3
```

