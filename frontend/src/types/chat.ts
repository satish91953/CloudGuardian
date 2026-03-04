export interface ChatRequest {
  message: string;
  conversation_id?: string;
  stream?: boolean;
  tools_enabled?: boolean;
}

export interface ChatResponse {
  response: string;
  conversation_id: string;
  tools_used?: Array<{ name: string; arguments: Record<string, unknown> }>;
  metadata?: Record<string, unknown>;
}

