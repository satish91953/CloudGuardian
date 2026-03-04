# Architecture Overview

CloudGuardian is an AI-powered DevOps agent that combines Ollama (AI model server) with MCP servers (tool providers) to automate infrastructure operations.

## System Architecture

```
┌─────────────┐
│   Frontend  │  Next.js/React
│   (Web UI)  │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Backend   │  FastAPI
│   (API)     │
└──────┬──────┘
       │
       ├──► Ollama (AI Model)
       │
       ├──► MCP Router
       │    ├──► AWS MCP Server
       │    ├──► Jenkins MCP Server
       │    └──► Other MCP Servers
       │
       ├──► PostgreSQL (Data)
       │
       └──► Chroma (Vector DB)
```

## Components

### Frontend
- **Next.js 14** with App Router
- **TypeScript** for type safety
- **Tailwind CSS** for styling
- **React Query** for state management

### Backend
- **FastAPI** with async/await
- **SQLAlchemy 2.0** for database
- **Pydantic v2** for validation
- **Alembic** for migrations

### AI & Tools
- **Ollama** - AI model server (llama3)
- **MCP Servers** - Tool providers
- **Chroma** - Vector database for RAG

## Data Flow

1. User sends query via frontend
2. Backend receives request
3. Agent orchestrator processes query
4. Ollama generates response (with tool calling)
5. MCP servers execute tools if needed
6. Response returned to user

## Key Features

- **AI-Powered**: Uses Ollama for natural language understanding
- **Tool Integration**: MCP servers provide tool access
- **Real-Time Data**: Always uses current infrastructure state
- **RAG System**: Retrieves current documentation
- **Web Search**: Fetches latest information when needed

