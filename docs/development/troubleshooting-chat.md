# Troubleshooting Chat API Errors

## Common Issues

### 1. Backend Can't Connect to Ollama

**Symptoms:**
- Chat requests return 500 error
- Backend logs show "Failed to connect to Ollama"

**Solution:**
1. Verify Ollama is running on host:
   ```bash
   curl http://localhost:11434/api/tags
   ```

2. Test connection from backend container:
   ```bash
   cd docker
   docker compose -f docker-compose.yml exec backend curl http://host.docker.internal:11434/api/tags
   ```

3. If connection fails, ensure `extra_hosts` is in docker-compose.yml:
   ```yaml
   backend:
     extra_hosts:
       - "host.docker.internal:host-gateway"
   ```

4. Restart backend:
   ```bash
   docker compose -f docker-compose.yml restart backend
   ```

### 2. CORS Errors

**Symptoms:**
- Browser console shows CORS errors
- Requests fail with "Access-Control-Allow-Origin" errors

**Solution:**
1. Check backend CORS configuration in `backend/app/core/config.py`
2. Ensure frontend URL is in `CORS_ORIGINS` list
3. Restart backend after changes

### 3. Database Connection Issues

**Symptoms:**
- Backend fails to start
- Database errors in logs

**Solution:**
1. Check PostgreSQL is running:
   ```bash
   docker compose -f docker-compose.yml ps postgres
   ```

2. Check database logs:
   ```bash
   docker compose -f docker-compose.yml logs postgres
   ```

3. Verify DATABASE_URL in docker-compose.yml matches postgres service

### 4. Model Not Found

**Symptoms:**
- Ollama connection works but generation fails
- Error: "model not found"

**Solution:**
1. List available models:
   ```bash
   ollama list
   ```

2. Pull required model:
   ```bash
   ollama pull llama3
   ```

3. Verify model name in backend config matches

### 5. Check Backend Logs

To see detailed error messages:

```bash
cd docker
docker compose -f docker-compose.yml logs --tail=100 backend
```

Look for:
- Connection errors
- Database errors
- Ollama API errors
- Python exceptions

### 6. Test Backend Health

```bash
curl http://localhost:8000/health
```

Should return: `{"status":"healthy",...}`

### 7. Test Chat Endpoint Directly

```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "hello", "stream": false, "tools_enabled": false}'
```

This will show the actual error message from the backend.

