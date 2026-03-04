import { api } from "./api";
import type { ChatRequest, ChatResponse } from "@/types/chat";

export const chatApi = {
  sendMessage: (data: ChatRequest) =>
    api.post<ChatResponse>("/api/v1/chat", data),
};

