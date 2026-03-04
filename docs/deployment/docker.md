# Docker Deployment

## Quick Start

1. Clone the repository
2. Copy environment files:
   ```bash
   cp backend/.env.example backend/.env
   cp frontend/.env.example frontend/.env.local
   ```
3. Start services:
   ```bash
   docker-compose up -d
   ```

## Services

- **Backend**: FastAPI application (port 8000)
- **Frontend**: Next.js application (port 3000)
- **PostgreSQL**: Database (port 5432)
- **Ollama**: AI model server (port 11434)
- **Chroma**: Vector database (port 8000)

## Environment Variables

See `.env.example` files in backend and frontend directories.

## Building Images

```bash
docker-compose build
```

## Viewing Logs

```bash
docker-compose logs -f
```

## Stopping Services

```bash
docker-compose down
```

## Production Deployment

For production, use:
- Environment-specific configurations
- Secrets management
- Health checks
- Resource limits
- Network security

