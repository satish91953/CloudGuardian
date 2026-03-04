"""
MCP Server management API endpoints
"""
from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List, Optional
from uuid import UUID

from app.schemas.mcp_server import (
    MCPServerCreate,
    MCPServerUpdate,
    MCPServerResponse,
    MCPServerTestResponse,
    MCPServerToolsResponse
)
from app.models.mcp_server import MCPServer, MCPServerStatus
from app.db.session import get_db
from app.services.mcp_manager import MCPManagerService

router = APIRouter()


@router.get("", response_model=List[MCPServerResponse])
async def list_mcp_servers(
    enabled: Optional[bool] = Query(None, description="Filter by enabled status"),
    type: Optional[str] = Query(None, description="Filter by server type"),
    status: Optional[str] = Query(None, description="Filter by connection status"),
    db: AsyncSession = Depends(get_db)
) -> List[MCPServerResponse]:
    """List all MCP servers"""
    query = select(MCPServer)
    
    if enabled is not None:
        query = query.where(MCPServer.enabled == enabled)
    if type:
        query = query.where(MCPServer.type == type)
    if status:
        query = query.where(MCPServer.status == status)
    
    result = await db.execute(query)
    servers = result.scalars().all()
    return [MCPServerResponse.model_validate(server) for server in servers]


@router.get("/{server_id}", response_model=MCPServerResponse)
async def get_mcp_server(
    server_id: UUID,
    db: AsyncSession = Depends(get_db)
) -> MCPServerResponse:
    """Get a single MCP server by ID"""
    result = await db.execute(select(MCPServer).where(MCPServer.id == server_id))
    server = result.scalar_one_or_none()
    
    if not server:
        raise HTTPException(status_code=404, detail="MCP server not found")
    
    return MCPServerResponse.model_validate(server)


@router.post("", response_model=MCPServerResponse, status_code=201)
async def create_mcp_server(
    server_data: MCPServerCreate,
    db: AsyncSession = Depends(get_db)
) -> MCPServerResponse:
    """Create a new MCP server"""
    # Validate transport-specific fields
    if server_data.transport == "stdio" and not server_data.command:
        raise HTTPException(400, "Command required for stdio transport")
    if server_data.transport == "http" and not server_data.url:
        raise HTTPException(400, "URL required for HTTP transport")
    
    # Check if name already exists
    existing = await db.execute(
        select(MCPServer).where(MCPServer.name == server_data.name)
    )
    if existing.scalar_one_or_none():
        raise HTTPException(400, "MCP server with this name already exists")
    
    # Create server
    server = MCPServer(**server_data.model_dump())
    db.add(server)
    await db.commit()
    await db.refresh(server)
    
    # Connect if enabled
    if server.enabled:
        mcp_manager = MCPManagerService(db)
        await mcp_manager.connect_server(server.id)
    
    return MCPServerResponse.model_validate(server)


@router.put("/{server_id}", response_model=MCPServerResponse)
async def update_mcp_server(
    server_id: UUID,
    server_data: MCPServerUpdate,
    db: AsyncSession = Depends(get_db)
) -> MCPServerResponse:
    """Update an existing MCP server"""
    result = await db.execute(select(MCPServer).where(MCPServer.id == server_id))
    server = result.scalar_one_or_none()
    
    if not server:
        raise HTTPException(status_code=404, detail="MCP server not found")
    
    # Update fields
    update_data = server_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(server, key, value)
    
    await db.commit()
    await db.refresh(server)
    
    # Reconnect if enabled
    if server.enabled:
        mcp_manager = MCPManagerService(db)
        await mcp_manager.reconnect_server(server.id)
    
    return MCPServerResponse.model_validate(server)


@router.delete("/{server_id}", status_code=204)
async def delete_mcp_server(
    server_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    """Delete an MCP server"""
    result = await db.execute(select(MCPServer).where(MCPServer.id == server_id))
    server = result.scalar_one_or_none()
    
    if not server:
        raise HTTPException(status_code=404, detail="MCP server not found")
    
    # Disconnect if connected
    mcp_manager = MCPManagerService(db)
    await mcp_manager.disconnect_server(server.id)
    
    await db.delete(server)
    await db.commit()


@router.post("/{server_id}/test", response_model=MCPServerTestResponse)
async def test_mcp_server(
    server_id: UUID,
    db: AsyncSession = Depends(get_db)
) -> MCPServerTestResponse:
    """Test MCP server connection"""
    result = await db.execute(select(MCPServer).where(MCPServer.id == server_id))
    server = result.scalar_one_or_none()
    
    if not server:
        raise HTTPException(status_code=404, detail="MCP server not found")
    
    mcp_manager = MCPManagerService(db)
    try:
        result = await mcp_manager.test_connection(server.id)
        return MCPServerTestResponse(
            success=True,
            status="connected",
            tools=result.get("tools", []),
            message="Connection successful"
        )
    except Exception as e:
        return MCPServerTestResponse(
            success=False,
            status="error",
            message=str(e),
            tools=None
        )


@router.post("/{server_id}/enable", response_model=MCPServerResponse)
async def toggle_mcp_server(
    server_id: UUID,
    enabled: bool,
    db: AsyncSession = Depends(get_db)
) -> MCPServerResponse:
    """Enable or disable an MCP server"""
    result = await db.execute(select(MCPServer).where(MCPServer.id == server_id))
    server = result.scalar_one_or_none()
    
    if not server:
        raise HTTPException(status_code=404, detail="MCP server not found")
    
    server.enabled = enabled
    await db.commit()
    await db.refresh(server)
    
    mcp_manager = MCPManagerService(db)
    if enabled:
        await mcp_manager.connect_server(server.id)
    else:
        await mcp_manager.disconnect_server(server.id)
    
    return MCPServerResponse.model_validate(server)


@router.get("/{server_id}/tools", response_model=MCPServerToolsResponse)
async def list_mcp_server_tools(
    server_id: UUID,
    db: AsyncSession = Depends(get_db)
) -> MCPServerToolsResponse:
    """List tools available from MCP server"""
    result = await db.execute(select(MCPServer).where(MCPServer.id == server_id))
    server = result.scalar_one_or_none()
    
    if not server:
        raise HTTPException(status_code=404, detail="MCP server not found")
    
    mcp_manager = MCPManagerService(db)
    tools = await mcp_manager.get_server_tools(server.id)
    
    return MCPServerToolsResponse(tools=tools)

