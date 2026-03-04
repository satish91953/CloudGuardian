# CloudGuardian Backend

FastAPI backend for CloudGuardian AI DevOps Agent.

## Features

- FastAPI with async/await
- PostgreSQL database with SQLAlchemy 2.0
- Ollama integration for AI model
- MCP server management
- Vector database (Chroma) for RAG
- RESTful API endpoints

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

3. Run database migrations:
```bash
alembic upgrade head
```

4. Start the server:
```bash
uvicorn app.main:app --reload
```

## API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc

## Development

Install dev dependencies:
```bash
pip install -r requirements-dev.txt
```

Run tests:
```bash
pytest
```

Format code:
```bash
black .
ruff check .
```

