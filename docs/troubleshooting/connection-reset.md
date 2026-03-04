# Connection Reset Error

If you see `curl: (56) Recv failure: Connection reset by peer`, the backend container is likely crashing or not starting properly.

## Check Backend Logs

```bash
cd docker
docker compose -f docker-compose.yml logs backend
```

Or for real-time logs:
```bash
docker compose -f docker-compose.yml logs -f backend
```

## Common Causes

### 1. Application Crash on Startup
- Import errors
- Database connection failures
- Missing environment variables
- Configuration errors

### 2. Port Binding Issues
- Port 8000 already in use
- Permission issues

### 3. Database Connection Problems
- PostgreSQL not ready
- Wrong DATABASE_URL
- Network connectivity issues

## Quick Diagnostic Steps

1. **Check if container is running:**
   ```bash
   docker compose -f docker-compose.yml ps backend
   ```

2. **Check recent logs:**
   ```bash
   docker compose -f docker-compose.yml logs backend --tail 50
   ```

3. **Try accessing from inside container:**
   ```bash
   docker compose -f docker-compose.yml exec backend curl http://localhost:8000/health
   ```

4. **Check if uvicorn is running:**
   ```bash
   docker compose -f docker-compose.yml exec backend ps aux | grep uvicorn
   ```

## Common Fixes

### Fix 1: Restart Backend
```bash
cd docker
docker compose -f docker-compose.yml restart backend
```

### Fix 2: Rebuild with Clean State
```bash
cd docker
docker compose -f docker-compose.yml down backend
docker compose -f docker-compose.yml up -d --build backend
```

### Fix 3: Check Database Connection
Make sure PostgreSQL is healthy:
```bash
docker compose -f docker-compose.yml ps postgres
```

### Fix 4: Check Environment Variables
```bash
docker compose -f docker-compose.yml exec backend env | grep -E "DATABASE|OLLAMA|CHROMA"
```

## What to Look For in Logs

Look for these error patterns:
- `ImportError` or `ModuleNotFoundError`
- `OperationalError` (database connection)
- `Address already in use` (port conflict)
- `Connection refused` (database/Chroma not ready)
- `AttributeError` or `TypeError` (code errors)

