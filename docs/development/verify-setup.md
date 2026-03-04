# Verify CloudGuardian Setup

## Quick Verification Steps

### 1. Check Ollama is Running ✅

The error "address already in use" means Ollama is already running - this is **GOOD**!

Verify Ollama is accessible:
```bash
curl http://localhost:11434/api/tags
```

Should return a list of available models.

### 2. Check Available Models

```bash
ollama list
```

If you need to pull the llama3 model:
```bash
ollama pull llama3
```

### 3. Check Docker Containers

```bash
cd docker
docker compose -f docker-compose.yml ps
```

All containers should show as "Up" or "Healthy".

### 4. Test Backend Health

```bash
curl http://localhost:8000/health
```

Should return: `{"status":"healthy"}`

### 5. Test Backend API Docs

Open in browser: http://localhost:8000/api/docs

### 6. Test Frontend

Open in browser: http://localhost:3000

### 7. Check Backend Logs

```bash
cd docker
docker compose -f docker-compose.yml logs --tail=50 backend
```

Look for:
- Database connection success
- Ollama connection (should show `http://host.docker.internal:11434`)
- Server started on port 8000

### 8. Check Frontend Logs

```bash
cd docker
docker compose -f docker-compose.yml logs --tail=50 frontend
```

### 9. Test Ollama Connection from Backend Container

```bash
cd docker
docker compose -f docker-compose.yml exec backend curl http://host.docker.internal:11434/api/tags
```

This verifies the backend container can reach your local Ollama instance.

## Common Issues

### Backend Can't Connect to Ollama

If backend logs show connection errors:
1. Verify Ollama is running: `curl http://localhost:11434/api/tags`
2. On macOS, `host.docker.internal` should work automatically
3. If not, you may need to add to docker-compose.yml:
   ```yaml
   backend:
     extra_hosts:
       - "host.docker.internal:host-gateway"
   ```

### Frontend Can't Connect to Backend

1. Check backend is running: `curl http://localhost:8000/health`
2. Check frontend environment variable: `NEXT_PUBLIC_API_URL=http://localhost:8000`
3. Check browser console for CORS errors

### Database Connection Issues

```bash
# Check PostgreSQL is healthy
docker compose -f docker-compose.yml ps postgres

# Check database logs
docker compose -f docker-compose.yml logs postgres

# Test connection
docker compose -f docker-compose.yml exec backend python -c "from app.db.session import engine; print('DB OK')"
```

## Next Steps

Once everything is verified:
1. Open http://localhost:3000
2. Navigate to MCP Servers page
3. Add your first MCP server
4. Test the chat interface

