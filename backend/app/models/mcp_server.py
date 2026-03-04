"""
MCP Server database model
"""
from sqlalchemy import Column, String, Boolean, JSON, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
import uuid
import enum

from app.db.base import Base, TimestampMixin


class MCPServerType(str, enum.Enum):
    """MCP Server type"""
    OFFICIAL = "official"
    CUSTOM = "custom"


class MCPServerTransport(str, enum.Enum):
    """MCP Server transport type"""
    STDIO = "stdio"
    HTTP = "http"
    SSE = "sse"


class MCPServerStatus(str, enum.Enum):
    """MCP Server connection status"""
    CONNECTED = "connected"
    DISCONNECTED = "disconnected"
    ERROR = "error"


class MCPServer(Base, TimestampMixin):
    """MCP Server model"""
    __tablename__ = "mcp_servers"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), unique=True, nullable=False, index=True)
    type = Column(SQLEnum(MCPServerType), nullable=False)
    transport = Column(SQLEnum(MCPServerTransport), nullable=False)
    command = Column(JSON, nullable=True)  # For stdio transport
    url = Column(String(500), nullable=True)  # For HTTP transport
    environment_variables = Column(JSON, default={}, nullable=False)
    configuration = Column(JSON, default={}, nullable=False)
    enabled = Column(Boolean, default=True, nullable=False, index=True)
    status = Column(SQLEnum(MCPServerStatus), default=MCPServerStatus.DISCONNECTED, nullable=False, index=True)
    last_connected = Column(String, nullable=True)
    
    def __repr__(self) -> str:
        return f"<MCPServer(name={self.name}, type={self.type}, status={self.status})>"

