# Development Setup

> **Note**: For detailed setup without Docker, see [Setup Without Docker](./setup-without-docker.md)

## Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- Docker (optional)

## Backend Setup

1. Navigate to backend:
   ```bash
   cd backend
   ```

2. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt
   ```

4. Set up environment:
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. Run migrations:
   ```bash
   alembic upgrade head
   ```

6. Start server:
   ```bash
   uvicorn app.main:app --reload
   ```

## Frontend Setup

1. Navigate to frontend:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment:
   ```bash
   cp .env.example .env.local
   # Edit .env.local with your settings
   ```

4. Start dev server:
   ```bash
   npm run dev
   ```

## Ollama Setup

1. Install Ollama: https://ollama.ai

2. Pull model:
   ```bash
   ollama pull llama3
   ```

3. Start Ollama:
   ```bash
   ollama serve
   ```

> **For detailed setup instructions without Docker**, see [Setup Without Docker](./setup-without-docker.md)

## Database Setup

1. Install PostgreSQL

2. Create database:
   ```sql
   CREATE DATABASE cloudguardian;
   CREATE USER cloudguardian WITH PASSWORD 'cloudguardian';
   GRANT ALL PRIVILEGES ON DATABASE cloudguardian TO cloudguardian;
   ```

## Development Tools

- **Backend**: Black, Ruff, mypy, pytest
- **Frontend**: ESLint, Prettier, Vitest, Playwright

