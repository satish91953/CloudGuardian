# API Endpoints

## Base URL

```
http://localhost:8000/api/v1
```

## Chat Endpoints

### POST `/chat`

Send a chat message to the AI agent.

**Request:**
```json
{
  "message": "List all AWS EC2 instances",
  "conversation_id": "optional-conversation-id",
  "stream": false,
  "tools_enabled": true
}
```

**Response:**
```json
{
  "response": "I'll list your EC2 instances...",
  "conversation_id": "conversation-id",
  "tools_used": [
    {
      "name": "list_instances",
      "arguments": {}
    }
  ],
  "metadata": {
    "model": "llama3"
  }
}
```

## MCP Server Endpoints

### GET `/mcp-servers`

List all MCP servers.

**Query Parameters:**
- `enabled` (boolean, optional)
- `type` (string, optional): "official" or "custom"
- `status` (string, optional): "connected", "disconnected", or "error"

**Response:**
```json
[
  {
    "id": "uuid",
    "name": "AWS MCP Server",
    "type": "official",
    "transport": "stdio",
    "status": "connected",
    "enabled": true,
    ...
  }
]
```

### POST `/mcp-servers`

Create a new MCP server.

**Request:**
```json
{
  "name": "Jenkins MCP Server",
  "type": "custom",
  "transport": "http",
  "url": "http://jenkins-mcp:8080",
  "enabled": true
}
```

### PUT `/mcp-servers/{id}`

Update an MCP server.

### DELETE `/mcp-servers/{id}`

Delete an MCP server.

### POST `/mcp-servers/{id}/test`

Test connection to an MCP server.

**Response:**
```json
{
  "success": true,
  "status": "connected",
  "message": "Connection successful",
  "tools": [...]
}
```

### POST `/mcp-servers/{id}/enable`

Enable or disable an MCP server.

**Query Parameters:**
- `enabled` (boolean, required)

### GET `/mcp-servers/{id}/tools`

List tools available from an MCP server.

