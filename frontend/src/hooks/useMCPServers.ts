import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { mcpApi } from "@/services/mcpApi";
import type { MCPServerCreate, MCPServerUpdate } from "@/types/mcp";

export function useMCPServers(params?: {
  enabled?: boolean;
  type?: string;
  status?: string;
}) {
  return useQuery({
    queryKey: ["mcp-servers", params],
    queryFn: async () => {
      const response = await mcpApi.list(params);
      return response.data;
    },
  });
}

export function useMCPServer(id: string) {
  return useQuery({
    queryKey: ["mcp-server", id],
    queryFn: async () => {
      const response = await mcpApi.get(id);
      return response.data;
    },
    enabled: !!id,
  });
}

export function useCreateMCPServer() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (data: MCPServerCreate) => mcpApi.create(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["mcp-servers"] });
    },
  });
}

export function useUpdateMCPServer() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: ({ id, data }: { id: string; data: MCPServerUpdate }) =>
      mcpApi.update(id, data),
    onSuccess: (_, variables) => {
      queryClient.invalidateQueries({ queryKey: ["mcp-servers"] });
      queryClient.invalidateQueries({ queryKey: ["mcp-server", variables.id] });
    },
  });
}

export function useDeleteMCPServer() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (id: string) => mcpApi.delete(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["mcp-servers"] });
    },
  });
}

export function useTestMCPServer() {
  return useMutation({
    mutationFn: (id: string) => mcpApi.test(id),
  });
}

export function useToggleMCPServer() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: ({ id, enabled }: { id: string; enabled: boolean }) =>
      mcpApi.toggle(id, enabled),
    onSuccess: (_, variables) => {
      queryClient.invalidateQueries({ queryKey: ["mcp-servers"] });
      queryClient.invalidateQueries({ queryKey: ["mcp-server", variables.id] });
    },
  });
}

export function useMCPServerTools(id: string) {
  return useQuery({
    queryKey: ["mcp-server-tools", id],
    queryFn: async () => {
      const response = await mcpApi.getTools(id);
      return response.data.tools;
    },
    enabled: !!id,
  });
}

