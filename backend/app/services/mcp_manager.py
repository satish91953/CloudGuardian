"""
MCP Manager service for managing MCP server connections
"""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List, Dict, Any, Optional
from uuid import UUID
import logging
import asyncio
import subprocess
import json

from app.models.mcp_server import MCPServer, MCPServerStatus, MCPServerTransport
from app.core.config import settings

logger = logging.getLogger(__name__)


class MCPManagerService:
    """Service for managing MCP server lifecycle"""
    
    def __init__(self, db: AsyncSession):
        self.db = db
        self.connected_servers: Dict[UUID, Any] = {}  # Store server connections
    
    async def connect_server(self, server_id: UUID) -> bool:
        """Connect to an MCP server"""
        result = await self.db.execute(
            select(MCPServer).where(MCPServer.id == server_id)
        )
        server = result.scalar_one_or_none()
        
        if not server:
            raise ValueError(f"MCP server {server_id} not found")
        
        try:
            if server.transport == MCPServerTransport.STDIO:
                connection = await self._connect_stdio(server)
            elif server.transport == MCPServerTransport.HTTP:
                connection = await self._connect_http(server)
            else:
                raise ValueError(f"Unsupported transport: {server.transport}")
            
            self.connected_servers[server_id] = connection
            server.status = MCPServerStatus.CONNECTED
            from datetime import datetime
            server.last_connected = datetime.now().isoformat()
            
            await self.db.commit()
            logger.info(f"Connected to MCP server: {server.name}")
            return True
        
        except Exception as e:
            logger.error(f"Failed to connect to MCP server {server.name}: {str(e)}")
            server.status = MCPServerStatus.ERROR
            await self.db.commit()
            raise
    
    async def disconnect_server(self, server_id: UUID) -> bool:
        """Disconnect from an MCP server"""
        if server_id in self.connected_servers:
            connection = self.connected_servers[server_id]
            # Clean up connection
            if hasattr(connection, 'terminate'):
                connection.terminate()
            del self.connected_servers[server_id]
        
        result = await self.db.execute(
            select(MCPServer).where(MCPServer.id == server_id)
        )
        server = result.scalar_one_or_none()
        
        if server:
            server.status = MCPServerStatus.DISCONNECTED
            await self.db.commit()
        
        logger.info(f"Disconnected from MCP server: {server_id}")
        return True
    
    async def reconnect_server(self, server_id: UUID) -> bool:
        """Reconnect to an MCP server"""
        await self.disconnect_server(server_id)
        return await self.connect_server(server_id)
    
    async def test_connection(self, server_id: UUID) -> Dict[str, Any]:
        """Test connection to an MCP server"""
        result = await self.db.execute(
            select(MCPServer).where(MCPServer.id == server_id)
        )
        server = result.scalar_one_or_none()
        
        if not server:
            raise ValueError(f"MCP server {server_id} not found")
        
        try:
            # Try to initialize and list tools
            if server.transport == MCPServerTransport.STDIO:
                tools = await self._test_stdio(server)
            elif server.transport == MCPServerTransport.HTTP:
                tools = await self._test_http(server)
            else:
                raise ValueError(f"Unsupported transport: {server.transport}")
            
            return {"tools": tools, "status": "connected"}
        
        except Exception as e:
            logger.error(f"Connection test failed: {str(e)}")
            raise
    
    async def get_server_tools(self, server_id: UUID) -> List[Dict[str, Any]]:
        """Get tools available from an MCP server"""
        if server_id not in self.connected_servers:
            # Try to connect first
            await self.connect_server(server_id)
        
        # TODO: Implement tool listing from MCP server
        return []
    
    async def list_all_tools(self) -> List[Dict[str, Any]]:
        """List all tools from all connected MCP servers"""
        all_tools = []
        
        result = await self.db.execute(
            select(MCPServer).where(MCPServer.enabled == True)
        )
        servers = result.scalars().all()
        
        for server in servers:
            if server.status == MCPServerStatus.CONNECTED:
                tools = await self.get_server_tools(server.id)
                all_tools.extend(tools)
        
        return all_tools
    
    async def _connect_stdio(self, server: MCPServer) -> subprocess.Popen:
        """Connect to MCP server via stdio"""
        env = {**server.environment_variables}
        process = await asyncio.create_subprocess_exec(
            *server.command,
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
            env=env
        )
        return process
    
    async def _connect_http(self, server: MCPServer) -> str:
        """Connect to MCP server via HTTP"""
        # TODO: Implement HTTP connection
        return server.url
    
    async def _test_stdio(self, server: MCPServer) -> List[Dict[str, Any]]:
        """Test stdio connection"""
        # TODO: Implement stdio test
        return []
    
    async def _test_http(self, server: MCPServer) -> List[Dict[str, Any]]:
        """Test HTTP connection"""
        # TODO: Implement HTTP test
        return []

