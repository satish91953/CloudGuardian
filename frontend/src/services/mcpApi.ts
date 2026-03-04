import { api } from "./api";
import type {
  MCPServer,
  MCPServerCreate,
  MCPServerUpdate,
  MCPServerTestResponse,
  MCPServerToolsResponse,
} from "@/types/mcp";

export const mcpApi = {
  list: (params?: { enabled?: boolean; type?: string; status?: string }) =>
    api.get<MCPServer[]>("/api/v1/mcp-servers", { params }),

  get: (id: string) => api.get<MCPServer>(`/api/v1/mcp-servers/${id}`),

  create: (data: MCPServerCreate) =>
    api.post<MCPServer>("/api/v1/mcp-servers", data),

  update: (id: string, data: MCPServerUpdate) =>
    api.put<MCPServer>(`/api/v1/mcp-servers/${id}`, data),

  delete: (id: string) => api.delete(`/api/v1/mcp-servers/${id}`),

  test: (id: string) =>
    api.post<MCPServerTestResponse>(`/api/v1/mcp-servers/${id}/test`),

  toggle: (id: string, enabled: boolean) =>
    api.post<MCPServer>(`/api/v1/mcp-servers/${id}/enable`, null, {
      params: { enabled },
    }),

  getTools: (id: string) =>
    api.get<MCPServerToolsResponse>(`/api/v1/mcp-servers/${id}/tools`),
};

