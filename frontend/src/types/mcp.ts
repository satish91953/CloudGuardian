export type MCPServerType = "official" | "custom";
export type MCPServerTransport = "stdio" | "http" | "sse";
export type MCPServerStatus = "connected" | "disconnected" | "error";

export interface MCPServer {
  id: string;
  name: string;
  type: MCPServerType;
  transport: MCPServerTransport;
  command?: string[];
  url?: string;
  environment_variables: Record<string, string>;
  configuration: Record<string, unknown>;
  enabled: boolean;
  status: MCPServerStatus;
  last_connected?: string;
  created_at: string;
  updated_at: string;
}

export interface MCPServerCreate {
  name: string;
  type: MCPServerType;
  transport: MCPServerTransport;
  command?: string[];
  url?: string;
  environment_variables?: Record<string, string>;
  configuration?: Record<string, unknown>;
  enabled?: boolean;
}

export interface MCPServerUpdate {
  name?: string;
  transport?: MCPServerTransport;
  command?: string[];
  url?: string;
  environment_variables?: Record<string, string>;
  configuration?: Record<string, unknown>;
  enabled?: boolean;
}

export interface MCPServerTestResponse {
  success: boolean;
  status: string;
  message: string;
  tools?: Array<{ name: string; description: string }>;
}

export interface MCPServerToolsResponse {
  tools: Array<{ name: string; description: string; inputSchema?: Record<string, unknown> }>;
}

