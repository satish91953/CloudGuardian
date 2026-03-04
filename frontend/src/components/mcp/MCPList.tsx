"use client";

import { useMCPServers } from "@/hooks/useMCPServers";
import Link from "next/link";

export function MCPList() {
  const { data: servers, isLoading, error } = useMCPServers();

  if (isLoading) return <div>Loading...</div>;
  if (error) return <div>Error loading MCP servers</div>;

  return (
    <div className="container mx-auto p-4">
      <div className="flex justify-between items-center mb-4">
        <h1 className="text-2xl font-bold">MCP Servers</h1>
        <Link
          href="/mcp-servers/add"
          className="px-4 py-2 bg-primary text-primary-foreground rounded-md hover:bg-primary/90"
        >
          Add Server
        </Link>
      </div>

      <div className="grid gap-4">
        {servers?.map((server) => (
          <div
            key={server.id}
            className="border rounded-lg p-4 hover:bg-muted/50"
          >
            <div className="flex justify-between items-start">
              <div>
                <h3 className="font-semibold">{server.name}</h3>
                <p className="text-sm text-muted-foreground">
                  {server.type} • {server.transport}
                </p>
                <p className="text-sm">
                  Status:{" "}
                  <span
                    className={
                      server.status === "connected"
                        ? "text-green-600"
                        : server.status === "error"
                        ? "text-red-600"
                        : "text-gray-600"
                    }
                  >
                    {server.status}
                  </span>
                </p>
              </div>
              <div className="flex gap-2">
                <Link
                  href={`/mcp-servers/${server.id}`}
                  className="px-3 py-1 text-sm border rounded hover:bg-muted"
                >
                  View
                </Link>
                <Link
                  href={`/mcp-servers/${server.id}/edit`}
                  className="px-3 py-1 text-sm border rounded hover:bg-muted"
                >
                  Edit
                </Link>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

