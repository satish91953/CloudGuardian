# Setup Without Docker

This guide explains how to run CloudGuardian locally without using Docker containers.

## Prerequisites

Before starting, ensure you have the following installed:

- **Python 3.11 or 3.12** - [Download Python](https://www.python.org/downloads/)
  - ⚠️ **Important**: Python 3.14 is not yet supported by some dependencies (asyncpg, pydantic-core)
  - Recommended: Python 3.11 or 3.12
- **Node.js 18+** - [Download Node.js](https://nodejs.org/)
- **PostgreSQL 15+** - [Download PostgreSQL](https://www.postgresql.org/download/)
- **Ollama** - [Download Ollama](https://ollama.ai)
- **Git** - For cloning the repository

### Verify Installations

```bash
python --version  # Should be 3.11 or 3.12 (NOT 3.14)
node --version    # Should be 18 or higher
psql --version    # Should be 15 or higher
ollama --version  # Should show version
```

### Python Version Issue

If you see build errors with `asyncpg` or `pydantic-core`, you're likely using Python 3.14. 

**Solution**: Use Python 3.11 or 3.12 instead:

```bash
# Check current Python version
python --version

# If it's 3.14, install Python 3.12
# macOS with Homebrew:
brew install python@3.12

# Then create venv with specific version:
python3.12 -m venv venv
source venv/bin/activate
```

## Step 1: Database Setup

### Create PostgreSQL Database

```bash
# Option 1: Using createdb command
createdb cloudguardian

# Option 2: Using psql
psql postgres
```

Then in psql:
```sql
CREATE DATABASE cloudguardian;
CREATE USER cloudguardian WITH PASSWORD 'cloudguardian';
GRANT ALL PRIVILEGES ON DATABASE cloudguardian TO cloudguardian;
\q
```

### Verify Database Connection

```bash
psql -U cloudguardian -d cloudguardian -h localhost
# If prompted, enter password: cloudguardian
```

## Step 2: Ollama Setup

### Install Ollama

**macOS:**
```bash
brew install ollama
# Or download from https://ollama.ai
```

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Windows:**
Download installer from https://ollama.ai

### Start Ollama Service

```bash
# Start Ollama server (runs in background)
ollama serve

# Or run in foreground to see logs
ollama serve
```

### Pull Required Model

In a new terminal:
```bash
ollama pull llama3
```

This will download the llama3 model (may take a few minutes depending on your internet speed).

### Verify Ollama

```bash
# List available models
ollama list

# Test Ollama
curl http://localhost:11434/api/tags
```

## Step 3: Backend Setup

### Navigate to Backend Directory

```bash
cd backend
```

### Create Virtual Environment

**Important**: Use Python 3.11 or 3.12 (not 3.14)

**If you don't have Python 3.12 installed**, see [Installing Python 3.12](./install-python-3.12.md) first.

**macOS/Linux:**
```bash
# Check if Python 3.12 is available
python3.12 --version  # If this works, use it
# OR
python3.11 --version  # If this works, use it

# Create venv with specific version
python3.12 -m venv venv  # Use 3.12 if available
# OR
python3.11 -m venv venv  # Use 3.11 if available
# OR (if default is 3.11/3.12)
python3 -m venv venv

source venv/bin/activate
```

**Windows:**
```bash
# Use Python 3.11 or 3.12
py -3.12 -m venv venv
# OR
py -3.11 -m venv venv
venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt.

**Verify Python version:**
```bash
python --version  # Should be 3.11.x or 3.12.x (NOT 3.14)
```

**If you see Python 3.14**, you need to install Python 3.12 first. See [Installing Python 3.12](./install-python-3.12.md).

### Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Configure Environment Variables

```bash
# Copy example file
cp .env.example .env

# Edit .env file with your editor
# Or use these commands to set values:
```

Edit `.env` file with these values (adjust as needed):

```env
# Application
APP_NAME=CloudGuardian
DEBUG=true
HOST=0.0.0.0
PORT=8000

# CORS
CORS_ORIGINS=["http://localhost:3000","http://localhost:3001"]

# Database - Update if your database is different
DATABASE_URL=postgresql+asyncpg://cloudguardian:cloudguardian@localhost:5432/cloudguardian

# Ollama
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama3

# Vector Database (optional - for RAG features)
CHROMA_HOST=localhost
CHROMA_PORT=8000
CHROMA_COLLECTION=cloudguardian_docs

# Security
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Logging
LOG_LEVEL=INFO
```

### Run Database Migrations

```bash
# Initialize Alembic (first time only)
alembic init app/db/migrations

# Create initial migration
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
alembic upgrade head
```

### Start Backend Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Verify Backend

Open in browser: http://localhost:8000/health

You should see:
```json
{
  "status": "healthy",
  "service": "cloudguardian-api",
  "version": "1.0.0"
}
```

API Documentation: http://localhost:8000/api/docs

## Step 4: Frontend Setup

### Navigate to Frontend Directory

Open a **new terminal** (keep backend running):

```bash
cd frontend
```

### Install Dependencies

```bash
npm install
```

This may take a few minutes on first run.

### Configure Environment Variables

```bash
# Copy example file
cp .env.example .env.local

# Edit if needed (default should work)
```

The `.env.local` file should contain:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Start Frontend Development Server

```bash
npm run dev
```

You should see:
```
▲ Next.js 14.0.4
- Local:        http://localhost:3000
- Ready in X ms
```

### Verify Frontend

Open in browser: http://localhost:3000

You should see the CloudGuardian homepage.

## Step 5: Optional - Chroma Vector Database

If you want to use RAG (Retrieval Augmented Generation) features:

### Option 1: In-Process (Simplest)

Chroma will run in-process with the backend. No additional setup needed if you have `chromadb` installed (included in requirements.txt).

### Option 2: Separate Service

```bash
# Using Docker (just for Chroma)
docker run -d -p 8001:8000 \
  -v chroma_data:/chroma/chroma \
  -e IS_PERSISTENT=TRUE \
  -e ANONYMIZED_TELEMETRY=FALSE \
  chromadb/chroma:latest
```

Update `.env`:
```env
CHROMA_HOST=localhost
CHROMA_PORT=8001
```

## Running the Application

### Start All Services

You need **3 terminals** running:

**Terminal 1 - Ollama:**
```bash
ollama serve
```

**Terminal 2 - Backend:**
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
uvicorn app.main:app --reload
```

**Terminal 3 - Frontend:**
```bash
cd frontend
npm run dev
```

### Access Points

- **Frontend UI**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/docs
- **Health Check**: http://localhost:8000/health

## Troubleshooting

### Database Connection Issues

```bash
# Check if PostgreSQL is running
pg_isready

# Check database exists
psql -l | grep cloudguardian

# Test connection
psql -U cloudguardian -d cloudguardian -h localhost
```

### Ollama Connection Issues

```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Restart Ollama
pkill ollama
ollama serve
```

### Backend Issues

```bash
# Check if port 8000 is in use
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Check Python version
python --version

# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### Frontend Issues

```bash
# Clear Next.js cache
rm -rf .next
npm run dev

# Reinstall dependencies
rm -rf node_modules
npm install
```

### Migration Issues

```bash
# Reset database (WARNING: deletes all data)
alembic downgrade base
alembic upgrade head

# Create new migration
alembic revision --autogenerate -m "Description"
alembic upgrade head
```

## Development Workflow

### Making Changes

1. **Backend Changes**: The server auto-reloads with `--reload` flag
2. **Frontend Changes**: Next.js hot-reloads automatically
3. **Database Changes**: Create new migration after model changes

### Running Tests

**Backend:**
```bash
cd backend
source venv/bin/activate
pytest
```

**Frontend:**
```bash
cd frontend
npm run test
```

### Code Formatting

**Backend:**
```bash
cd backend
source venv/bin/activate
black .
ruff check .
```

**Frontend:**
```bash
cd frontend
npm run format
npm run lint
```

## Stopping Services

Press `Ctrl+C` in each terminal to stop:
1. Frontend (Terminal 3)
2. Backend (Terminal 2)
3. Ollama (Terminal 1)

## Next Steps

- [Add MCP Servers](../user-guide/mcp-management.md)
- [API Documentation](../api/endpoints.md)
- [Architecture Overview](../architecture/overview.md)

## Quick Reference

```bash
# Start Ollama
ollama serve

# Start Backend
cd backend && source venv/bin/activate && uvicorn app.main:app --reload

# Start Frontend
cd frontend && npm run dev

# Run Migrations
cd backend && source venv/bin/activate && alembic upgrade head

# Run Tests
cd backend && source venv/bin/activate && pytest
cd frontend && npm run test
```

