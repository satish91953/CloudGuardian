---
name: MCP Server Management GUI
overview: Build a web-based GUI for managing MCP servers with full CRUD operations (add, edit, remove, integrate/test connections). Includes backend API endpoints, database models, and a modern React-based frontend interface.
todos:
  - id: mcp-db-model
    content: Create database model for MCP servers with all required fields (name, type, transport, command, url, env vars, config, status)
    status: pending
  - id: mcp-db-migration
    content: Create database migration for mcp_servers table with indexes
    status: pending
    dependencies:
      - mcp-db-model
  - id: mcp-manager-service
    content: Build MCP Manager service for lifecycle management (connect, disconnect, test, get tools)
    status: pending
    dependencies:
      - mcp-db-model
  - id: mcp-api-list
    content: Create GET /api/v1/mcp-servers endpoint to list all MCP servers with filtering
    status: pending
    dependencies:
      - mcp-db-model
  - id: mcp-api-create
    content: Create POST /api/v1/mcp-servers endpoint to add new MCP server
    status: pending
    dependencies:
      - mcp-manager-service
  - id: mcp-api-update
    content: Create PUT /api/v1/mcp-servers/{id} endpoint to update MCP server
    status: pending
    dependencies:
      - mcp-manager-service
  - id: mcp-api-delete
    content: Create DELETE /api/v1/mcp-servers/{id} endpoint to remove MCP server
    status: pending
    dependencies:
      - mcp-manager-service
  - id: mcp-api-test
    content: Create POST /api/v1/mcp-servers/{id}/test endpoint to test connection
    status: pending
    dependencies:
      - mcp-manager-service
  - id: mcp-api-toggle
    content: Create POST /api/v1/mcp-servers/{id}/enable endpoint to enable/disable server
    status: pending
    dependencies:
      - mcp-manager-service
  - id: mcp-api-tools
    content: Create GET /api/v1/mcp-servers/{id}/tools endpoint to list available tools
    status: pending
    dependencies:
      - mcp-manager-service
  - id: ui-setup
    content: Set up React/Next.js frontend project with Tailwind CSS and required dependencies
    status: pending
  - id: ui-mcp-list
    content: Build MCP Server List component with table/card view, filtering, and search
    status: pending
    dependencies:
      - ui-setup
  - id: ui-mcp-form
    content: Build MCP Server Form component for add/edit with validation (name, type, transport, command/url, env vars)
    status: pending
    dependencies:
      - ui-setup
  - id: ui-test-connection
    content: Build Test Connection component with status feedback and tool listing
    status: pending
    dependencies:
      - ui-setup
  - id: ui-mcp-details
    content: Build MCP Server Details page showing full configuration, status, tools, and logs
    status: pending
    dependencies:
      - ui-setup
  - id: ui-api-integration
    content: Create API service layer and React hooks for MCP server operations
    status: pending
    dependencies:
      - ui-setup
  - id: ui-pages
    content: "Create pages: MCP servers list, add MCP server, edit MCP server, MCP server details"
    status: pending
    dependencies:
      - ui-mcp-list
      - ui-mcp-form
      - ui-mcp-details
  - id: ui-routing
    content: Set up routing between MCP management pages
    status: pending
    dependencies:
      - ui-pages
---

# MCP Server Management GUI

## Overview

Build a comprehensive web-based GUI for managing MCP servers. Users can add, edit, remove, and test/integrate MCP servers through an intuitive interface. This focuses solely on the management interface, not building MCP servers themselves.

## Architecture

```mermaid
flowchart TD
    User[User] --> WebUI[Web GUI<br/>React/Next.js]
    WebUI --> API[FastAPI Backend<br/>MCP Management API]
    API --> Database[(PostgreSQL<br/>MCP Configs)]
    API --> MCPManager[MCP Manager Service]
    MCPManager --> MCPRouter[MCP Router]
    MCPRouter --> MCPServers[Connected MCP Servers]
    
    WebUI --> Components[UI Components]
    Components --> AddForm[Add MCP Form]
    Components --> EditForm[Edit MCP Form]
    Components --> ListView[MCP List View]
    Components --> TestButton[Test Connection]
```



## Backend Implementation

### Database Models

**`database/models/mcp_server.py`**

- MCP Server model with fields:
- `id` (UUID, primary key)
- `name` (string, unique)
- `type` (enum: official, custom)
- `transport` (enum: stdio, http, sse)
- `command` (JSON array for stdio commands)
- `url` (string for HTTP transport)
- `environment_variables` (JSON object)
- `configuration` (JSON object for custom settings)
- `enabled` (boolean)
- `status` (enum: connected, disconnected, error)
- `last_connected` (timestamp)
- `created_at` (timestamp)
- `updated_at` (timestamp)

### API Endpoints

**`gateway/api/mcp_servers.py`**

1. **GET `/api/v1/mcp-servers`**

- List all MCP servers
- Query params: `enabled`, `type`, `status`
- Returns: Array of MCP server objects

2. **GET `/api/v1/mcp-servers/{id}`**

- Get single MCP server details
- Returns: MCP server object

3. **POST `/api/v1/mcp-servers`**

- Add new MCP server
- Request body: MCP server configuration
- Returns: Created MCP server object

4. **PUT `/api/v1/mcp-servers/{id}`**

- Update existing MCP server
- Request body: Updated configuration
- Returns: Updated MCP server object

5. **DELETE `/api/v1/mcp-servers/{id}`**

- Remove MCP server
- Returns: Success message

6. **POST `/api/v1/mcp-servers/{id}/test`**

- Test MCP server connection
- Returns: Connection status and test results

7. **POST `/api/v1/mcp-servers/{id}/enable`**

- Enable/disable MCP server
- Returns: Updated status

8. **GET `/api/v1/mcp-servers/{id}/tools`**

- List tools available from MCP server
- Returns: Array of tool definitions

### MCP Manager Service

**`orchestrator/mcp_manager.py`**

- Manages MCP server lifecycle
- Handles connection/disconnection
- Tests server connectivity
- Loads server configurations
- Integrates with MCP router

## Frontend Implementation

### Technology Stack

- **Framework**: React with Next.js or React with Vite
- **UI Library**: Tailwind CSS + shadcn/ui or Material-UI
- **State Management**: React Query / TanStack Query
- **Forms**: React Hook Form
- **HTTP Client**: Axios or Fetch API

### Key Components

**1. MCP Server List View**

- Table/card view of all MCP servers
- Shows: name, type, status, last connected, enabled toggle
- Actions: Edit, Delete, Test, View Tools
- Filtering and search

**2. Add MCP Server Form**

- Form fields:
- Name (required)
- Type (official/custom dropdown)
- Transport (stdio/http/sse)
- Command/URL (conditional based on transport)
- Environment variables (key-value pairs)
- Configuration (JSON editor)
- Enabled toggle
- Validation
- Submit handler

**3. Edit MCP Server Form**

- Pre-populated form with existing data
- Same fields as Add form
- Update handler

**4. Test Connection Component**

- Button to test MCP server connection
- Shows connection status
- Displays error messages if connection fails
- Shows available tools on success

**5. MCP Server Details View**

- Full server information
- Connection status
- Available tools list
- Configuration JSON viewer
- Activity logs

## File Structure

```javascript
cloudguardian/
├── gateway/
│   ├── api/
│   │   └── mcp_servers.py          # MCP management API endpoints
│   └── main.py
│
├── orchestrator/
│   ├── mcp_manager.py              # MCP server lifecycle management
│   └── mcp_router.py                # Existing router
│
├── database/
│   ├── models/
│   │   └── mcp_server.py            # MCP server database model
│   └── migrations/
│       └── 001_create_mcp_servers.py
│
├── ui/
│   └── web/
│       ├── src/
│       │   ├── components/
│       │   │   ├── mcp/
│       │   │   │   ├── MCPList.tsx
│       │   │   │   ├── MCPForm.tsx
│       │   │   │   ├── MCPCard.tsx
│       │   │   │   ├── TestConnection.tsx
│       │   │   │   └── MCPDetails.tsx
│       │   │   └── common/
│       │   │       ├── Button.tsx
│       │   │       ├── Input.tsx
│       │   │       └── Modal.tsx
│       │   ├── pages/
│       │   │   └── mcp-servers/
│       │   │       ├── index.tsx    # List page
│       │   │       ├── add.tsx      # Add page
│       │   │       └── [id].tsx     # Edit/Details page
│       │   ├── hooks/
│       │   │   └── useMCPServers.ts
│       │   ├── services/
│       │   │   └── mcpApi.ts
│       │   └── App.tsx
│       └── package.json
│
└── config/
    └── mcp_templates.yaml           # Pre-defined MCP server templates
```



## Implementation Details

### Backend API Example

```python
# gateway/api/mcp_servers.py
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from database.models.mcp_server import MCPServer
from orchestrator.mcp_manager import MCPManager

router = APIRouter(prefix="/api/v1/mcp-servers", tags=["mcp-servers"])

class MCPServerCreate(BaseModel):
    name: str
    type: str  # "official" or "custom"
    transport: str  # "stdio", "http", "sse"
    command: Optional[List[str]] = None
    url: Optional[str] = None
    environment_variables: Optional[Dict[str, str]] = {}
    configuration: Optional[Dict[str, Any]] = {}
    enabled: bool = True

class MCPServerUpdate(BaseModel):
    name: Optional[str] = None
    transport: Optional[str] = None
    command: Optional[List[str]] = None
    url: Optional[str] = None
    environment_variables: Optional[Dict[str, str]] = None
    configuration: Optional[Dict[str, Any]] = None
    enabled: Optional[bool] = None

@router.get("", response_model=List[MCPServer])
async def list_mcp_servers(
    enabled: Optional[bool] = None,
    type: Optional[str] = None,
    status: Optional[str] = None
):
    """List all MCP servers with optional filters"""
    query = MCPServer.query()
    if enabled is not None:
        query = query.filter(MCPServer.enabled == enabled)
    if type:
        query = query.filter(MCPServer.type == type)
    if status:
        query = query.filter(MCPServer.status == status)
    return query.all()

@router.post("", response_model=MCPServer)
async def create_mcp_server(server_data: MCPServerCreate):
    """Add a new MCP server"""
    # Validate configuration
    if server_data.transport == "stdio" and not server_data.command:
        raise HTTPException(400, "Command required for stdio transport")
    if server_data.transport == "http" and not server_data.url:
        raise HTTPException(400, "URL required for HTTP transport")
    
    # Create server record
    server = MCPServer(**server_data.dict())
    db.session.add(server)
    db.session.commit()
    
    # Initialize connection if enabled
    if server.enabled:
        manager = MCPManager()
        await manager.connect_server(server.id)
    
    return server

@router.put("/{server_id}", response_model=MCPServer)
async def update_mcp_server(server_id: str, server_data: MCPServerUpdate):
    """Update an existing MCP server"""
    server = MCPServer.query.get_or_404(server_id)
    
    # Update fields
    update_data = server_data.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(server, key, value)
    
    db.session.commit()
    
    # Reconnect if enabled
    if server.enabled:
        manager = MCPManager()
        await manager.reconnect_server(server.id)
    
    return server

@router.delete("/{server_id}")
async def delete_mcp_server(server_id: str):
    """Remove an MCP server"""
    server = MCPServer.query.get_or_404(server_id)
    
    # Disconnect if connected
    manager = MCPManager()
    await manager.disconnect_server(server.id)
    
    db.session.delete(server)
    db.session.commit()
    
    return {"message": "MCP server deleted successfully"}

@router.post("/{server_id}/test")
async def test_mcp_server(server_id: str):
    """Test MCP server connection"""
    server = MCPServer.query.get_or_404(server_id)
    manager = MCPManager()
    
    try:
        result = await manager.test_connection(server.id)
        return {
            "success": True,
            "status": "connected",
            "tools": result.get("tools", []),
            "message": "Connection successful"
        }
    except Exception as e:
        return {
            "success": False,
            "status": "error",
            "message": str(e)
        }

@router.post("/{server_id}/enable")
async def toggle_mcp_server(server_id: str, enabled: bool):
    """Enable or disable an MCP server"""
    server = MCPServer.query.get_or_404(server_id)
    manager = MCPManager()
    
    server.enabled = enabled
    db.session.commit()
    
    if enabled:
        await manager.connect_server(server.id)
    else:
        await manager.disconnect_server(server.id)
    
    return {"message": f"MCP server {'enabled' if enabled else 'disabled'}"}

@router.get("/{server_id}/tools")
async def list_mcp_server_tools(server_id: str):
    """List tools available from MCP server"""
    server = MCPServer.query.get_or_404(server_id)
    manager = MCPManager()
    
    tools = await manager.get_server_tools(server.id)
    return {"tools": tools}
```



### Frontend Component Example

```typescript
// ui/web/src/components/mcp/MCPForm.tsx
import { useState } from 'react';
import { useForm } from 'react-hook-form';
import { MCPServerCreate } from '@/types/mcp';

interface MCPFormProps {
  initialData?: MCPServerCreate;
  onSubmit: (data: MCPServerCreate) => Promise<void>;
  onCancel: () => void;
}

export function MCPForm({ initialData, onSubmit, onCancel }: MCPFormProps) {
  const { register, handleSubmit, watch, formState: { errors } } = useForm<MCPServerCreate>({
    defaultValues: initialData
  });
  
  const transport = watch('transport');
  
  const onFormSubmit = async (data: MCPServerCreate) => {
    await onSubmit(data);
  };
  
  return (
    <form onSubmit={handleSubmit(onFormSubmit)} className="space-y-4">
      <div>
        <label>Name *</label>
        <input {...register('name', { required: true })} />
        {errors.name && <span>Name is required</span>}
      </div>
      
      <div>
        <label>Type *</label>
        <select {...register('type', { required: true })}>
          <option value="official">Official</option>
          <option value="custom">Custom</option>
        </select>
      </div>
      
      <div>
        <label>Transport *</label>
        <select {...register('transport', { required: true })}>
          <option value="stdio">stdio</option>
          <option value="http">HTTP</option>
          <option value="sse">SSE</option>
        </select>
      </div>
      
      {transport === 'stdio' && (
        <div>
          <label>Command *</label>
          <input 
            placeholder='["npx", "@modelcontextprotocol/server-aws"]'
            {...register('command')}
          />
        </div>
      )}
      
      {transport === 'http' && (
        <div>
          <label>URL *</label>
          <input 
            type="url"
            placeholder="http://mcp-server:8080"
            {...register('url')}
          />
        </div>
      )}
      
      <div>
        <label>Environment Variables</label>
        {/* Key-value pair editor */}
      </div>
      
      <div>
        <label>Configuration (JSON)</label>
        <textarea {...register('configuration')} />
      </div>
      
      <div>
        <label>
          <input type="checkbox" {...register('enabled')} />
          Enabled
        </label>
      </div>
      
      <div className="flex gap-2">
        <button type="submit">Save</button>
        <button type="button" onClick={onCancel}>Cancel</button>
      </div>
    </form>
  );
}
```



## Features

1. **Add MCP Server**

- Form with validation
- Support for official and custom servers
- Multiple transport types (stdio, HTTP, SSE)
- Environment variable management
- JSON configuration editor

2. **Edit MCP Server**

- Pre-populated form
- Update configuration
- Reconnect on save

3. **Remove MCP Server**

- Confirmation dialog
- Automatic disconnection
- Cleanup from router

4. **Test/Integrate MCP Server**

- Test connection button
- Real-time status feedback
- List available tools
- Error message display

5. **List View**

- Table/card layout
- Status indicators
- Quick actions (enable/disable, test, edit, delete)
- Filtering and search

6. **Server Details**

- Full configuration view
- Connection status
- Available tools
- Activity logs
- Connection history

## Database Schema

```sql
CREATE TABLE mcp_servers (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) UNIQUE NOT NULL,
    type VARCHAR(50) NOT NULL CHECK (type IN ('official', 'custom')),
    transport VARCHAR(50) NOT NULL CHECK (transport IN ('stdio', 'http', 'sse')),
    command JSONB,
    url VARCHAR(500),
    environment_variables JSONB DEFAULT '{}',
    configuration JSONB DEFAULT '{}',
    enabled BOOLEAN DEFAULT true,
    status VARCHAR(50) DEFAULT 'disconnected' CHECK (status IN ('connected', 'disconnected', 'error')),
    last_connected TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_mcp_servers_enabled ON mcp_servers(enabled);
CREATE INDEX idx_mcp_servers_status ON mcp_servers(status);
```



## Success Criteria

1. Users can add new MCP servers through GUI