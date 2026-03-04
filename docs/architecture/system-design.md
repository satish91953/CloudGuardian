# System Design

## Design Principles

1. **Separation of Concerns**: Frontend, backend, and services are clearly separated
2. **Async First**: All I/O operations are asynchronous
3. **Type Safety**: Full TypeScript and Python type hints
4. **Scalability**: Designed to scale horizontally
5. **Security**: Authentication and authorization built-in

## Technology Stack

### Frontend
- Next.js 14 (App Router)
- TypeScript
- Tailwind CSS
- React Query
- React Hook Form
- Zod

### Backend
- FastAPI
- Python 3.11+
- SQLAlchemy 2.0
- Pydantic v2
- Alembic
- AsyncPG

### Infrastructure
- PostgreSQL
- Chroma (Vector DB)
- Ollama
- Docker

## Database Schema

### MCP Servers
- Stores MCP server configurations
- Tracks connection status
- Manages server lifecycle

### Incidents
- Stores incident records
- Tracks investigation status
- Links to RCA and resolutions

## API Design

RESTful API with:
- `/api/v1/chat` - Chat endpoints
- `/api/v1/mcp-servers` - MCP server management
- Standard HTTP status codes
- JSON request/response

## Security

- JWT authentication (ready for implementation)
- CORS configuration
- Environment variable management
- Input validation with Pydantic

