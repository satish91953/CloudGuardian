---
name: CloudGuardian MVP Implementation
overview: Transform the high-level roadmap into an actionable 4-week MVP implementation plan with specific file structures, dependencies, and technical specifications for building the AI DevOps Agent with Ollama and MCP integration.
todos:
  - id: week1-structure
    content: Create project directory structure and configuration files (gateway/, orchestrator/, models/, config/, docker/)
    status: pending
  - id: week1-fastapi
    content: Build FastAPI backend with chat endpoint, health checks, and error handling in gateway/main.py
    status: pending
    dependencies:
      - week1-structure
  - id: week1-ollama
    content: Implement Ollama client wrapper in models/ollama_client.py with llama3 model integration
    status: pending
    dependencies:
      - week1-structure
  - id: week1-agent
    content: Create core agent orchestration class in orchestrator/agent.py for message handling
    status: pending
    dependencies:
      - week1-fastapi
      - week1-ollama
  - id: week1-docker
    content: Create docker-compose.yml with Ollama and application services, test local deployment
    status: pending
    dependencies:
      - week1-fastapi
      - week1-ollama
  - id: week2-mcp-base
    content: Build base MCP server class in mcp-servers/base.py with JSON-RPC protocol handling
    status: pending
    dependencies:
      - week1-agent
  - id: week2-aws-mcp
    content: Implement AWS MCP server with EC2 and CloudWatch tools (list_instances, get_cpu_metrics, get_status_checks, restart_instance)
    status: pending
    dependencies:
      - week2-mcp-base
  - id: week2-k8s-mcp
    content: Implement Kubernetes MCP server with pod and deployment tools (get_pods, get_logs, rollout_restart)
    status: pending
    dependencies:
      - week2-mcp-base
  - id: week2-tool-router
    content: Build tool routing system in orchestrator/tool_router.py with allowlist policy and audit logging
    status: pending
    dependencies:
      - week2-aws-mcp
      - week2-k8s-mcp
  - id: week3-alert-ingestion
    content: Create alert ingestion service for Prometheus webhooks and CloudWatch alarms in incident-engine/alert_ingestion.py
    status: pending
    dependencies:
      - week2-tool-router
  - id: week3-workflow
    content: Build alert workflow engine and investigation orchestrator in incident-engine/workflow.py and orchestrator/investigator.py
    status: pending
    dependencies:
      - week3-alert-ingestion
  - id: week3-rca
    content: Implement RCA generation system with timeline builder in incident-engine/rca.py and timeline_builder.py
    status: pending
    dependencies:
      - week3-workflow
  - id: week3-slack
    content: Add Slack integration for alert notifications and RCA reports in integrations/slack.py
    status: pending
    dependencies:
      - week3-rca
  - id: week4-database
    content: Set up PostgreSQL with SQLAlchemy models and migrations for incidents, approvals, and audit logs
    status: pending
  - id: week4-vectordb
    content: Integrate Chroma vector database for incident memory with embeddings and retrieval in vector-db/
    status: pending
    dependencies:
      - week4-database
  - id: week4-memory
    content: Build memory management system for incident learning and context retrieval in orchestrator/memory.py
    status: pending
    dependencies:
      - week4-vectordb
  - id: week4-approval
    content: Implement approval workflow for destructive actions in approval/workflow.py and handler.py
    status: pending
    dependencies:
      - week4-database
  - id: week4-audit
    content: Create comprehensive audit logging system in audit/logger.py with persistence and query interface
    status: pending
    dependencies:
      - week4-database
---

# CloudGuardian MVP Imple

mentation Plan

## Overview

This plan transforms the strategic roadmap into actionable implementation steps for a 4-week MVP that delivers a working AI DevOps Agent with Ollama integration, MCP servers for AWS/Kubernetes, alert auto-investigation, and approval workflows.

## Architecture Overview

```mermaid
flowchart TD
    User[User/Web/Slack] --> Gateway[API Gateway]
    Gateway --> Auth[Auth Service]
    Auth --> Orchestrator[Agent Orchestrator]
    Orchestrator --> Ollama[Ollama Client]
    Orchestrator --> MCPRouter[MCP Router]
    MCPRouter --> AWSServer[AWS MCP Server]
    MCPRouter --> K8sServer[K8s MCP Server]
    Orchestrator --> Memory[Memory/Vector DB]
    Orchestrator --> Approval[Approval Workflow]
    AWSServer --> AWS[AWS APIs]
    K8sServer --> K8s[Kubernetes API]
    Orchestrator --> AlertEngine[Alert Engine]
    AlertEngine --> Slack[Slack Integration]
```



## Week 1: Core Agent + Ollama Foundation

### Project Structure Setup

Create the foundational directory structure:

- `gateway/` - FastAPI API gateway
- `orchestrator/` - Agent orchestration logic
- `models/` - Ollama client and prompt templates
- `mcp-servers/` - MCP server implementations
- `config/` - Configuration management
- `docker/` - Docker configurations
- `tests/` - Test suite

### Key Files to Create

**`gateway/main.py`**

- FastAPI application setup
- Health check endpoint
- Chat endpoint (POST `/api/v1/chat`)
- Request/response models
- Error handling middleware

**`models/ollama_client.py`**

- Ollama client wrapper
- Connection management
- Model selection (llama3)
- Streaming response support
- Error handling and retries

**`orchestrator/agent.py`**

- Core agent class
- Message handling
- Tool calling orchestration
- Response formatting

**`config/settings.py`**

- Environment-based configuration
- Ollama endpoint configuration
- Logging configuration
- Feature flags

**`docker/docker-compose.yml`**

- Ollama service
- Application service
- Network configuration
- Volume mounts

**`requirements.txt`**

- FastAPI, uvicorn
- ollama Python client
- pydantic for validation
- python-dotenv for config

### Deliverables

- Working FastAPI backend with chat endpoint
- Ollama integration functional
- Docker setup for local development
- Basic logging infrastructure
- Health checks and monitoring endpoints

## Week 2: MCP Integration

### MCP Server Architecture

**`mcp-servers/base.py`**

- Base MCP server class
- Tool registration system
- JSON-RPC protocol handling
- Error response formatting
- Timeout management

**`mcp-servers/aws/server.py`**

- AWS MCP server implementation
- Tool definitions:
- `list_instances` - List EC2 instances
- `get_cpu_metrics` - CloudWatch CPU metrics
- `get_status_checks` - Instance status checks
- `restart_instance` - Instance restart (with approval flag)

**`mcp-servers/aws/ec2_tools.py`**

- Boto3 EC2 client wrapper
- Instance listing with filtering
- Status check retrieval
- Restart operation (idempotent)

**`mcp-servers/aws/cloudwatch_tools.py`**

- CloudWatch metrics client
- CPU utilization queries
- Metric aggregation logic

**`mcp-servers/kubernetes/server.py`**

- Kubernetes MCP server
- Tool definitions:
- `get_pods` - List pods with filters
- `get_logs` - Pod log retrieval
- `rollout_restart` - Deployment restart

**`mcp-servers/kubernetes/pod_tools.py`**

- Kubernetes client wrapper
- Pod operations
- Log streaming
- Deployment management

**`orchestrator/tool_router.py`**

- MCP server discovery
- Tool routing logic
- Allowlist policy enforcement
- Tool execution with timeouts
- Audit logging

**`policy-engine/rules.py`**

- Tool allowlist configuration
- Permission rules
- Approval requirement definitions

**`policy-engine/enforcement.py`**

- Policy evaluation engine
- Approval workflow triggers
- Action blocking logic

### Deliverables

- Two functional MCP servers (AWS, Kubernetes)
- Tool routing and execution system
- Allowlist policy enforcement
- Audit logging for all tool calls
- Structured JSON responses

## Week 3: Alert Auto Investigation

**`incident-engine/alert_ingestion.py`**

- Prometheus webhook receiver
- CloudWatch alarm parser
- Alert normalization
- Alert deduplication

**`incident-engine/workflow.py`**

- Alert workflow engine
- State machine for alert processing
- AI investigation trigger
- RCA generation orchestration

**`incident-engine/rca.py`**

- Root cause analysis logic
- Tool call sequence generation
- Evidence collection
- RCA report formatting

**`incident-engine/timeline_builder.py`**

- Event timeline construction
- Chronological ordering
- Event correlation

**`integrations/slack.py`**

- Slack webhook client
- Alert notification formatting
- RCA report posting
- Interactive approval buttons

**`orchestrator/investigator.py`**

- Alert investigation agent
- Automated tool calling
- Evidence gathering
- Fix suggestion generation

### Deliverables

- Alert ingestion from Prometheus/CloudWatch
- Automated AI investigation workflow
- RCA report generation
- Slack integration for notifications
- Suggested fix recommendations

## Week 4: Memory + Approval + Audit

**`database/models.py`**

- SQLAlchemy models:
- Incident model
- Approval request model
- Audit log model
- Tool execution model

**`database/migrations/`**

- Alembic migration setup
- Initial schema migrations

**`vector-db/embeddings.py`**

- Text embedding generation
- Chroma client integration
- Embedding model selection

**`vector-db/retriever.py`**

- Similar incident retrieval
- Context injection for agent
- Memory search and ranking

**`orchestrator/memory.py`**

- Memory management system
- Incident storage
- Context retrieval for agent
- Learning from past incidents

**`approval/workflow.py`**

- Approval request creation
- Approval state management
- Timeout handling
- Approval notification system

**`approval/handler.py`**

- Approval API endpoints
- Approval decision processing
- Action execution after approval

**`audit/logger.py`**

- Comprehensive audit logging
- Structured log format
- Log persistence
- Query interface

### Deliverables

- PostgreSQL database with incident storage
- Chroma vector database for memory
- Approval workflow for destructive actions
- Full audit logging system
- Incident learning and context retrieval

## Technical Considerations

### Configuration Management

- Environment variables for all secrets
- Config files for non-sensitive settings
- Multi-environment support (dev/staging/prod)

### Error Handling

- Graceful degradation when services unavailable
- Retry logic with exponential backoff
- User-friendly error messages
- Comprehensive error logging

### Testing Strategy

- Unit tests for core logic
- Integration tests for MCP servers
- End-to-end tests for workflows
- Mock external services (AWS, K8s)

### Security

- Input validation on all endpoints
- Rate limiting per user/IP
- Secrets management (no hardcoded credentials)
- Audit trail for all actions

### Observability

- Structured logging (JSON format)
- Health check endpoints
- Metrics collection (Prometheus format)
- Distributed tracing preparation

## Dependencies Between Weeks

- Week 1 provides foundation for all subsequent work
- Week 2 depends on Week 1's orchestrator structure
- Week 3 depends on Week 2's MCP tool system
- Week 4 integrates all previous components

## Success Criteria