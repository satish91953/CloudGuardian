"""
MCP Server Pydantic schemas
"""
from pydantic import BaseModel, Field
from typing import Optional, Dict, List, Any
from datetime import datetime
from uuid import UUID

from app.models.mcp_server import MCPServerType, MCPServerTransport, MCPServerStatus


class MCPServerBase(BaseModel):
    """Base MCP Server schema"""
    name: str = Field(..., min_length=1, max_length=255, description="MCP server name")
    type: MCPServerType = Field(..., description="Server type (official or custom)")
    transport: MCPServerTransport = Field(..., description="Transport type (stdio, http, sse)")
    command: Optional[List[str]] = Field(None, description="Command for stdio transport")
    url: Optional[str] = Field(None, description="URL for HTTP transport")
    environment_variables: Dict[str, str] = Field(default_factory=dict, description="Environment variables")
    configuration: Dict[str, Any] = Field(default_factory=dict, description="Additional configuration")
    enabled: bool = Field(default=True, description="Whether server is enabled")


class MCPServerCreate(MCPServerBase):
    """Schema for creating MCP server"""
    pass


class MCPServerUpdate(BaseModel):
    """Schema for updating MCP server"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    transport: Optional[MCPServerTransport] = None
    command: Optional[List[str]] = None
    url: Optional[str] = None
    environment_variables: Optional[Dict[str, str]] = None
    configuration: Optional[Dict[str, Any]] = None
    enabled: Optional[bool] = None


class MCPServerResponse(MCPServerBase):
    """Schema for MCP server response"""
    id: UUID
    status: MCPServerStatus
    last_connected: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class MCPServerTestResponse(BaseModel):
    """Schema for MCP server test response"""
    success: bool
    status: str
    message: str
    tools: Optional[List[Dict[str, Any]]] = None


class MCPServerToolsResponse(BaseModel):
    """Schema for MCP server tools response"""
    tools: List[Dict[str, Any]]

