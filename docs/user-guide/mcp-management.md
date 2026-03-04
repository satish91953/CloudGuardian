# MCP Server Management

## Overview

MCP (Model Context Protocol) servers provide tools that the AI agent can use to interact with your infrastructure.

## Adding an MCP Server

1. Navigate to **MCP Servers** page
2. Click **Add Server**
3. Fill in the form:
   - **Name**: Unique name for the server
   - **Type**: Official or Custom
   - **Transport**: stdio, http, or sse
   - **Command/URL**: Based on transport type
   - **Environment Variables**: Key-value pairs
   - **Configuration**: Additional settings
4. Click **Save**

## Testing Connection

1. Go to server details page
2. Click **Test Connection**
3. View connection status and available tools

## Managing Servers

- **Edit**: Update server configuration
- **Enable/Disable**: Toggle server availability
- **Delete**: Remove server (with confirmation)
- **View Tools**: See available tools from server

## Server Types

### Official Servers
- AWS MCP Server
- Terraform MCP Server
- Grafana MCP Server

### Custom Servers
- Jenkins MCP Server
- Database MCP Servers
- Custom tool integrations

## Best Practices

- Test connections before enabling
- Use descriptive names
- Keep environment variables secure
- Monitor connection status
- Review available tools regularly

