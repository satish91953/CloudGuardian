# Quick Start (Ollama Already Running)

If you already have Ollama installed and running, you can skip the Ollama setup step.

## Current Status

✅ **Ollama** - Already installed and running  
❌ **Python 3.12** - Need to install (currently have 3.14)  
❌ **Backend** - Need to set up  
❌ **Frontend** - Need to set up  
❌ **Database** - Need to set up  

## Quick Setup Steps

### 1. Install Python 3.12

You need Python 3.12 (not 3.14). Choose one:

**Option A: Homebrew**
```bash
brew install python@3.12
```

**Option B: Direct Download**
- Visit: https://www.python.org/downloads/release/python-3127/
- Download and install macOS installer

### 2. Set Up Backend

```bash
cd backend

# Remove old venv (if exists)
rm -rf venv

# Create new venv with Python 3.12
python3.12 -m venv venv
source venv/bin/activate

# Verify Python version (should be 3.12.x)
python --version

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Set Up Database

```bash
# Create database
createdb cloudguardian

# Or using psql:
psql postgres -c "CREATE DATABASE cloudguardian;"
psql postgres -c "CREATE USER cloudguardian WITH PASSWORD 'cloudguardian';"
psql postgres -c "GRANT ALL PRIVILEGES ON DATABASE cloudguardian TO cloudguardian;"
```

### 4. Configure Backend

```bash
cd backend
cp .env.example .env

# Edit .env - make sure Ollama URL is correct:
# OLLAMA_URL=http://localhost:11434
```

### 5. Run Migrations

```bash
cd backend
source venv/bin/activate
alembic upgrade head
```

### 6. Start Backend

```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload
```

### 7. Set Up Frontend (New Terminal)

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

## Verify Ollama Connection

Test that backend can connect to Ollama:

```bash
curl http://localhost:11434/api/tags
```

Should return list of models. If you need to pull llama3:

```bash
ollama pull llama3
```

## Access Application

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/api/docs

## Alternative: Use Docker (Easiest)

If Python 3.12 installation is problematic, use Docker:

```bash
cd docker
docker compose -f docker-compose.yml up -d
```

Docker will:
- Use correct Python version automatically
- Set up PostgreSQL
- Connect to your local Ollama (if accessible)
- Or run Ollama in container

You can configure Docker to use your existing Ollama by updating `docker-compose.yml` to point to `host.docker.internal:11434` instead of the ollama service.

