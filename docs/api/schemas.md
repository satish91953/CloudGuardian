# API Schemas

## MCPServer

```typescript
{
  id: string (UUID)
  name: string
  type: "official" | "custom"
  transport: "stdio" | "http" | "sse"
  command?: string[]  // For stdio
  url?: string        // For http
  environment_variables: Record<string, string>
  configuration: Record<string, any>
  enabled: boolean
  status: "connected" | "disconnected" | "error"
  last_connected?: string (ISO datetime)
  created_at: string (ISO datetime)
  updated_at: string (ISO datetime)
}
```

## ChatRequest

```typescript
{
  message: string
  conversation_id?: string
  stream?: boolean
  tools_enabled?: boolean
}
```

## ChatResponse

```typescript
{
  response: string
  conversation_id: string
  tools_used?: Array<{
    name: string
    arguments: any
  }>
  metadata?: Record<string, any>
}
```

