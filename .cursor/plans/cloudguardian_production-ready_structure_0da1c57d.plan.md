---
name: CloudGuardian Production-Ready Structure
overview: Create a production-ready project structure with separate frontend, backend, and docs folders following 2026 best practices including TypeScript, modern React patterns, FastAPI with async/await, comprehensive documentation, testing, CI/CD, and security best practices.
todos:
  - id: create-structure
    content: Create root project structure with frontend/, backend/, docs/, and docker/ folders
    status: in_progress
  - id: backend-setup
    content: Set up backend structure with FastAPI, models, services, API routes following 2026 best practices
    status: pending
    dependencies:
      - create-structure
  - id: frontend-setup
    content: Set up frontend structure with Next.js/React, TypeScript, Tailwind CSS following 2026 best practices
    status: pending
    dependencies:
      - create-structure
  - id: docs-setup
    content: Create documentation structure with architecture, API, deployment, and user guides
    status: pending
    dependencies:
      - create-structure
  - id: docker-setup
    content: Create Docker configurations for backend and frontend with docker-compose
    status: pending
    dependencies:
      - create-structure
  - id: config-files
    content: Create configuration files (.gitignore, README, pyproject.toml, package.json, etc.)
    status: pending
    dependencies:
      - create-structure
---

# CloudGuardian Production-Ready Structure

## Project Structure (2026 Best Practices)

```javascript
cloudguardian/
├── frontend/                    # React/Next.js frontend
│   ├── src/
│   │   ├── app/                 # Next.js app router (if using Next.js)
│   │   ├── components/          # React components
│   │   ├── hooks/               # Custom React hooks
│   │   ├── services/            # API services
│   │   ├── lib/                 # Utilities and helpers
│   │   ├── types/               # TypeScript types
│   │   └── styles/              # Global styles
│   ├── public/                  # Static assets
│   ├── tests/                   # Frontend tests
│   ├── .env.local               # Local environment variables
│   ├── .env.example             # Example env file
│   ├── package.json
│   ├── tsconfig.json            # TypeScript config
│   ├── tailwind.config.js       # Tailwind CSS config
│   ├── next.config.js           # Next.js config (if using)
│   └── README.md
│
├── backend/                     # FastAPI backend
│   ├── app/
│   │   ├── api/                 # API routes
│   │   │   ├── v1/
│   │   │   │   ├── chat.py
│   │   │   │   └── mcp_servers.py
│   │   │   └── __init__.py
│   │   ├── core/                # Core functionality
│   │   │   ├── config.py        # Settings and configuration
│   │   │   ├── security.py      # Authentication/authorization
│   │   │   └── dependencies.py  # FastAPI dependencies
│   │   ├── models/              # Database models
│   │   │   ├── mcp_server.py
│   │   │   └── incident.py
│   │   ├── schemas/             # Pydantic schemas
│   │   │   ├── mcp_server.py
│   │   │   └── chat.py
│   │   ├── services/            # Business logic
│   │   │   ├── agent.py
│   │   │   ├── ollama_client.py
│   │   │   ├── mcp_manager.py
│   │   │   └── rag_service.py
│   │   ├── db/                  # Database utilities
│   │   │   ├── base.py          # Base class
│   │   │   ├── session.py       # Database session
│   │   │   └── migrations/      # Alembic migrations
│   │   ├── vector_db/           # Vector database
│   │   │   ├── chroma_client.py
│   │   │   └── embeddings.py
│   │   └── main.py              # FastAPI app entry
│   ├── tests/                   # Backend tests
│   │   ├── unit/
│   │   ├── integration/
│   │   └── e2e/
│   ├── alembic.ini               # Alembic config
│   ├── requirements.txt          # Python dependencies
│   ├── requirements-dev.txt      # Dev dependencies
│   ├── .env.example
│   ├── pyproject.toml            # Modern Python project config
│   └── README.md
│
├── docs/                        # Documentation
│   ├── architecture/            # Architecture docs
│   │   ├── overview.md
│   │   ├── system-design.md
│   │   └── data-flow.md
│   ├── api/                     # API documentation
│   │   ├── endpoints.md
│   │   └── schemas.md
│   ├── deployment/              # Deployment guides
│   │   ├── docker.md
│   │   ├── kubernetes.md
│   │   └── production.md
│   ├── development/             # Dev guides
│   │   ├── setup.md
│   │   ├── contributing.md
│   │   └── testing.md
│   ├── user-guide/              # User documentation
│   │   ├── getting-started.md
│   │   └── mcp-management.md
│   └── README.md
│
├── docker/                      # Docker configurations
│   ├── Dockerfile.backend
│   ├── Dockerfile.frontend
│   └── docker-compose.yml
│
├── .github/                     # GitHub workflows
│   └── workflows/
│       ├── ci.yml
│       └── cd.yml
│
├── .gitignore
├── README.md                     # Main project README
├── LICENSE
└── pyproject.toml                # Root project config
```



## 2026 Best Practices Implementation

### Frontend Best Practices

1. **TypeScript** - Full type safety
2. **Next.js 14+** - App Router, Server Components
3. **React Query** - Server state management
4. **Tailwind CSS** - Utility-first styling
5. **shadcn/ui** - Accessible component library
6. **React Hook Form** - Form management
7. **Zod** - Schema validation
8. **ESLint + Prettier** - Code quality
9. **Vitest** - Fast testing
10. **Playwright** - E2E testing

### Backend Best Practices

1. **FastAPI** - Modern async Python framework
2. **Pydantic v2** - Data validation
3. **SQLAlchemy 2.0** - Modern ORM
4. **Alembic** - Database migrations
5. **Async/await** - Non-blocking I/O
6. **Type hints** - Full type coverage
7. **Dependency injection** - Clean architecture
8. **Structured logging** - JSON logs
9. **pytest** - Testing framework
10. **Black + Ruff** - Code formatting/linting

### DevOps Best Practices

1. **Docker** - Containerization
2. **Docker Compose** - Local development
3. **GitHub Actions** - CI/CD