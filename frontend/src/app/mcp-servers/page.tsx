import { MCPList } from "@/components/mcp/MCPList";
import { ProtectedRoute } from "@/components/auth/ProtectedRoute";

export default function MCPServersPage() {
  return (
    <ProtectedRoute>
      <MCPList />
    </ProtectedRoute>
  );
}

