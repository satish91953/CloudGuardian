# Troubleshooting Guide

## Common Issues and Solutions

### Python Version Compatibility

**Problem**: Build errors with `asyncpg` or `pydantic-core`:
```
ERROR: Failed building wheel for asyncpg
ERROR: Failed building wheel for pydantic-core
```

**Cause**: Python 3.14 is too new. Some packages don't support it yet.

**Solution**: Use Python 3.11 or 3.12:

```bash
# Check Python version
python --version

# If it's 3.14, install Python 3.12
# macOS:
brew install python@3.12

# Create venv with Python 3.12
python3.12 -m venv venv
source venv/bin/activate

# Verify version
python --version  # Should show 3.12.x

# Reinstall dependencies
pip install -r requirements.txt
```

### Database Connection Issues

**Problem**: `Connection refused` or `database does not exist`

**Solution**:
```bash
# Check PostgreSQL is running
pg_isready

# Create database if missing
createdb cloudguardian

# Or using psql:
psql postgres -c "CREATE DATABASE cloudguardian;"
```

### Ollama Connection Issues

**Problem**: `Failed to connect to Ollama`

**Solution**:
```bash
# Check Ollama is running
curl http://localhost:11434/api/tags

# Start Ollama if not running
ollama serve

# Pull model if missing
ollama pull llama3
```

### Port Already in Use

**Problem**: `Address already in use` on port 8000 or 3000

**Solution**:
```bash
# Find process using port
lsof -i :8000  # macOS/Linux
lsof -i :3000

# Kill the process
kill -9 <PID>

# Or change port in .env file
PORT=8001  # Backend
# Or in frontend/.env.local
# NEXT_PUBLIC_API_URL=http://localhost:8001
```

### Module Import Errors

**Problem**: `ModuleNotFoundError` or `ImportError`

**Solution**:
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### Migration Errors

**Problem**: `alembic upgrade head` fails

**Solution**:
```bash
# Check database connection
psql -U cloudguardian -d cloudguardian

# Reset migrations (WARNING: deletes data)
alembic downgrade base
alembic upgrade head

# Or create fresh migration
alembic revision --autogenerate -m "Fix migration"
alembic upgrade head
```

### Frontend Build Errors

**Problem**: Next.js build fails or TypeScript errors

**Solution**:
```bash
# Clear Next.js cache
rm -rf .next
rm -rf node_modules

# Reinstall dependencies
npm install

# Run type check
npm run type-check

# Fix formatting
npm run format
```

### CORS Errors

**Problem**: CORS errors in browser console

**Solution**: Update `backend/.env`:
```env
CORS_ORIGINS=["http://localhost:3000","http://127.0.0.1:3000"]
```

### Environment Variables Not Loading

**Problem**: Configuration not being read

**Solution**:
```bash
# Ensure .env file exists
cp .env.example .env

# Check file is in correct location
# Backend: backend/.env
# Frontend: frontend/.env.local

# Restart server after changing .env
```

### Chroma Vector DB Issues

**Problem**: Chroma connection errors

**Solution**:
```bash
# Option 1: Use in-process (no separate service needed)
# Just ensure chromadb is installed
pip install chromadb

# Option 2: Run Chroma separately
docker run -d -p 8001:8000 chromadb/chroma
```

### Permission Errors

**Problem**: Permission denied errors

**Solution**:
```bash
# Fix file permissions
chmod +x scripts/*.sh  # If using scripts

# Check virtual environment permissions
ls -la venv/

# Recreate venv if needed
rm -rf venv
python3.12 -m venv venv
source venv/bin/activate
```

## Getting Help

If you encounter issues not covered here:

1. Check the logs:
   - Backend: Check terminal output
   - Frontend: Check browser console and terminal

2. Verify all prerequisites are installed correctly

3. Check environment variables are set correctly

4. Review the [Setup Guide](./setup-without-docker.md)

5. Check GitHub issues (if applicable)

