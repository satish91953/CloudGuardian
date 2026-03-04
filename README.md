# CloudGuardian

AI-Powered DevOps Agent with Ollama and MCP Integration

## Overview

CloudGuardian is an intelligent DevOps agent that combines:
- **Ollama** - AI model server (llama3) for natural language understanding
- **MCP Servers** - Tool providers for infrastructure operations
- **Real-Time Data** - Always uses current infrastructure state
- **RAG System** - Retrieves current documentation

## Features

- 🤖 **AI-Powered Chat** - Natural language interaction with your infrastructure
- 🔧 **MCP Server Management** - Add, edit, and manage MCP servers via GUI
- 🔄 **Real-Time Operations** - Always uses current data, not training data
- 📊 **Tool Integration** - Connect to AWS, Jenkins, databases, and more
- 🚀 **Production Ready** - Docker, Kubernetes, and deployment guides

## Quick Start

### Prerequisites

- Docker and Docker Compose
- Or: Python 3.11+, Node.js 18+, PostgreSQL 15+

### Using Docker (Recommended)

```bash
# Clone repository
git clone <repository-url>
cd CloudGuardian1

# Copy environment files
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env.local

# Start services
cd docker
docker-compose up -d

# Access application
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/api/docs
```

### Manual Setup (Without Docker)

See [Setup Without Docker](./docs/development/setup-without-docker.md) for detailed step-by-step instructions.

Or see [Development Setup](./docs/development/setup.md) for quick reference.

## Project Structure

```
cloudguardian/
├── frontend/          # Next.js frontend
├── backend/           # FastAPI backend
├── docs/              # Documentation
└── docker/            # Docker configurations
```

## Documentation

- [Getting Started](./docs/user-guide/getting-started.md)
- [Architecture](./docs/architecture/overview.md)
- [API Documentation](./docs/api/endpoints.md)
- [Deployment Guide](./docs/deployment/docker.md)
- [Development Guide](./docs/development/setup.md)

## Technology Stack

### Frontend
- Next.js 14 (App Router)
- TypeScript
- Tailwind CSS
- React Query

### Backend
- FastAPI
- Python 3.11+
- SQLAlchemy 2.0
- Pydantic v2

### Infrastructure
- PostgreSQL
- Chroma (Vector DB)
- Ollama
- Docker

## Development

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# Frontend
cd frontend
npm install
npm run dev
```

## Contributing

See [Contributing Guide](./docs/development/contributing.md)

## License

[Add your license here]

## Support

[Add support information here]

