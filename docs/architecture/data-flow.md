# Data Flow

## Chat Request Flow

```
User Query
    │
    ▼
Frontend (React)
    │
    ▼
Backend API (FastAPI)
    │
    ├──► Query Analyzer
    │    └──► Determines data needs
    │
    ├──► Context Builder
    │    ├──► RAG System (Documentation)
    │    ├──► Real-Time Data (MCP Servers)
    │    └──► Web Search (if needed)
    │
    ├──► Agent Service
    │    └──► Builds enriched prompt
    │
    ├──► Ollama Client
    │    └──► Generates response
    │
    └──► Response Formatter
         └──► Returns to user
```

## MCP Server Management Flow

```
User Action (Add/Edit/Delete)
    │
    ▼
Frontend Form
    │
    ▼
Backend API
    │
    ├──► Validation (Pydantic)
    │
    ├──► Database (PostgreSQL)
    │
    ├──► MCP Manager
    │    ├──► Connect/Disconnect
    │    ├──► Test Connection
    │    └──► Get Tools
    │
    └──► Response
```

## Tool Calling Flow

```
User Query (needs tool)
    │
    ▼
Agent Service
    │
    ├──► Identifies tool needed
    │
    ├──► MCP Router
    │    └──► Routes to correct MCP server
    │
    ├──► MCP Server
    │    └──► Executes tool
    │
    ├──► Tool Result
    │
    └──► Ollama (with result)
         └──► Final response
```

