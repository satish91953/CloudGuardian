"use client";

import { useState, useRef, useEffect } from "react";
import { Send, Loader2, Bot, User, Sparkles, Plus, LogOut } from "lucide-react";
import { MessageContent } from "./MessageContent";
import { useAuth } from "@/contexts/AuthContext";

interface Message {
  role: "user" | "assistant";
  content: string;
  timestamp?: Date | string;
}

const STORAGE_KEY = "cloudguardian_chat";
const CONVERSATION_KEY = "cloudguardian_conversation_id";

// Helper functions for localStorage
const saveMessages = (messages: Message[]) => {
  try {
    const messagesToSave = messages.map((msg) => ({
      ...msg,
      timestamp: msg.timestamp instanceof Date ? msg.timestamp.toISOString() : msg.timestamp,
    }));
    localStorage.setItem(STORAGE_KEY, JSON.stringify(messagesToSave));
  } catch (error) {
    console.error("Failed to save messages:", error);
  }
};

const loadMessages = (): Message[] => {
  try {
    const stored = localStorage.getItem(STORAGE_KEY);
    if (stored) {
      const parsed = JSON.parse(stored) as Array<{ role: string; content: string; timestamp?: string }>;
      return parsed.map((msg) => ({
        role: msg.role as "user" | "assistant",
        content: msg.content,
        timestamp: msg.timestamp ? new Date(msg.timestamp) : undefined,
      }));
    }
  } catch (error) {
    console.error("Failed to load messages:", error);
  }
  return [];
};

const saveConversationId = (id: string | undefined) => {
  try {
    if (id) {
      localStorage.setItem(CONVERSATION_KEY, id);
    } else {
      localStorage.removeItem(CONVERSATION_KEY);
    }
  } catch (error) {
    console.error("Failed to save conversation ID:", error);
  }
};

const loadConversationId = (): string | undefined => {
  try {
    return localStorage.getItem(CONVERSATION_KEY) || undefined;
  } catch (error) {
    console.error("Failed to load conversation ID:", error);
    return undefined;
  }
};

export function ChatInterface() {
  const { user, logout } = useAuth();
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState<Message[]>(() => loadMessages());
  const [conversationId, setConversationId] = useState<string | undefined>(() => loadConversationId());
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLTextAreaElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  // Save messages to localStorage whenever they change
  useEffect(() => {
    if (messages.length > 0) {
      saveMessages(messages);
    }
  }, [messages]);

  // Save conversation ID to localStorage whenever it changes
  useEffect(() => {
    saveConversationId(conversationId);
  }, [conversationId]);

  useEffect(() => {
    // Auto-resize textarea
    if (inputRef.current) {
      inputRef.current.style.height = "auto";
      inputRef.current.style.height = `${Math.min(inputRef.current.scrollHeight, 120)}px`;
    }
  }, [message]);

  const [isStreaming, setIsStreaming] = useState(false);

  const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    if (!message.trim() || isStreaming) return;

    const userMessage: Message = {
      role: "user",
      content: message.trim(),
      timestamp: new Date(),
    };
    const currentMessage = message.trim();
    setMessage("");

    // Add user message and placeholder for assistant response
    const assistantMessageIndex = messages.length + 1;
    setMessages((prev: Message[]) => {
      return [...prev, userMessage, { role: "assistant", content: "", timestamp: new Date() }];
    });
    setIsStreaming(true);

    try {
      const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000"}/api/v1/chat`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            message: currentMessage,
            conversation_id: conversationId,
            stream: true,
            tools_enabled: true,
          }),
        }
      );

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const reader = response.body?.getReader();
      const decoder = new TextDecoder();

      if (!reader) {
        throw new Error("No response body");
      }

      let fullResponse = "";
      let buffer = "";

      while (true) {
        const { done, value } = await reader.read();
        if (done) break;

        buffer += decoder.decode(value, { stream: true });
        const lines = buffer.split("\n\n");
        buffer = lines.pop() || "";

        for (const line of lines) {
          if (line.startsWith("data: ")) {
            try {
              const data = JSON.parse(line.slice(6));
              
              if (data.type === "start") {
                if (data.conversation_id) {
                  setConversationId(data.conversation_id);
                }
              } else if (data.type === "chunk") {
                fullResponse += data.content;
                setMessages((prev: Message[]) => {
                  const updated = [...prev];
                  if (updated[assistantMessageIndex]) {
                    updated[assistantMessageIndex] = {
                      ...updated[assistantMessageIndex],
                      content: fullResponse,
                    };
                  }
                  return updated;
                });
              } else if (data.type === "done") {
                if (data.conversation_id) {
                  setConversationId(data.conversation_id);
                }
                fullResponse = data.response || fullResponse;
                setMessages((prev: Message[]) => {
                  const updated = [...prev];
                  if (updated[assistantMessageIndex]) {
                    updated[assistantMessageIndex] = {
                      ...updated[assistantMessageIndex],
                      content: fullResponse,
                    };
                  }
                  return updated;
                });
                break;
              } else if (data.type === "error") {
                throw new Error(data.error || "Unknown error");
              }
            } catch (e) {
              console.error("Error parsing SSE data:", e);
            }
          }
        }
      }
    } catch (error) {
      console.error("Error sending message:", error);
      setMessages((prev: Message[]) => {
        const updated = [...prev];
        if (updated[assistantMessageIndex]) {
          updated[assistantMessageIndex] = {
            ...updated[assistantMessageIndex],
            content: "Sorry, I encountered an error. Please try again.",
          };
        }
        return updated;
      });
    } finally {
      setIsStreaming(false);
    }
  };

  const formatTime = (date?: Date | string) => {
    if (!date) return "";
    const dateObj = date instanceof Date ? date : new Date(date);
    if (isNaN(dateObj.getTime())) return "";
    return new Intl.DateTimeFormat("en-US", {
      hour: "numeric",
      minute: "2-digit",
    }).format(dateObj);
  };

  return (
    <div className="flex flex-col h-screen max-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-50 dark:from-slate-900 dark:via-slate-800 dark:to-slate-900">
      {/* Modern Header */}
      <div className="border-b border-slate-200/80 dark:border-slate-700/80 bg-white/80 dark:bg-slate-800/80 backdrop-blur-lg shadow-sm">
        <div className="px-6 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="p-2 bg-gradient-to-br from-blue-500 to-indigo-600 rounded-xl shadow-lg">
                <Sparkles className="h-5 w-5 text-white" />
              </div>
              <div>
                <h1 className="text-xl font-bold bg-gradient-to-r from-blue-600 to-indigo-600 bg-clip-text text-transparent">
                  CloudGuardian
                </h1>
                <p className="text-xs text-slate-500 dark:text-slate-400">AI-Powered DevOps Assistant</p>
              </div>
            </div>
            <div className="flex items-center gap-2">
              {user && (
                <div className="text-sm text-slate-600 dark:text-slate-400 mr-2">
                  {user.username}
                </div>
              )}
              {messages.length > 0 && (
                <button
                  onClick={() => {
                    if (confirm("Start a new chat? This will clear the current conversation.")) {
                      setMessages([]);
                      setConversationId(undefined);
                      setMessage("");
                      localStorage.removeItem(STORAGE_KEY);
                      localStorage.removeItem(CONVERSATION_KEY);
                    }
                  }}
                  disabled={isStreaming}
                  className="flex items-center gap-2 px-4 py-2 text-sm font-medium text-slate-700 dark:text-slate-300 bg-white dark:bg-slate-700 border border-slate-300 dark:border-slate-600 rounded-lg hover:bg-slate-50 dark:hover:bg-slate-600 transition-colors disabled:opacity-50 disabled:cursor-not-allowed shadow-sm"
                  title="Start new chat"
                >
                  <Plus className="h-4 w-4" />
                  <span>New Chat</span>
                </button>
              )}
              <button
                onClick={logout}
                className="flex items-center gap-2 px-4 py-2 text-sm font-medium text-slate-700 dark:text-slate-300 bg-white dark:bg-slate-700 border border-slate-300 dark:border-slate-600 rounded-lg hover:bg-slate-50 dark:hover:bg-slate-600 transition-colors shadow-sm"
                title="Logout"
              >
                <LogOut className="h-4 w-4" />
                <span>Logout</span>
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Messages Container */}
      <div className="flex-1 overflow-y-auto px-4 py-6 space-y-6 scroll-smooth">
        {messages.length === 0 ? (
          <div className="flex items-center justify-center h-full">
            <div className="text-center max-w-md px-6">
              <div className="inline-flex p-4 bg-gradient-to-br from-blue-100 to-indigo-100 dark:from-blue-900/20 dark:to-indigo-900/20 rounded-2xl mb-4">
                <Bot className="h-12 w-12 text-blue-600 dark:text-blue-400" />
              </div>
              <h2 className="text-2xl font-bold text-slate-800 dark:text-slate-200 mb-2">
                Welcome to CloudGuardian!
              </h2>
              <p className="text-slate-600 dark:text-slate-400 mb-6">
                I&apos;m your AI DevOps assistant. Ask me anything about infrastructure, deployments, monitoring, or automation.
              </p>
              <div className="flex flex-wrap gap-2 justify-center">
                {["Check server status", "Deploy application", "Monitor logs", "Optimize performance"].map((suggestion) => (
                  <button
                    key={suggestion}
                    onClick={() => setMessage(suggestion)}
                    className="px-4 py-2 text-sm bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-full hover:bg-slate-50 dark:hover:bg-slate-700 transition-colors text-slate-700 dark:text-slate-300"
                  >
                    {suggestion}
                  </button>
                ))}
              </div>
              {messages.length > 0 && (
                <button
                  onClick={() => {
                    if (confirm("Are you sure you want to clear all messages?")) {
                      setMessages([]);
                      setConversationId(undefined);
                      localStorage.removeItem(STORAGE_KEY);
                      localStorage.removeItem(CONVERSATION_KEY);
                    }
                  }}
                  className="mt-4 px-4 py-2 text-sm bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800 rounded-full hover:bg-red-100 dark:hover:bg-red-900/30 transition-colors text-red-600 dark:text-red-400"
                >
                  Clear Chat History
                </button>
              )}
            </div>
          </div>
        ) : (
          messages.map((msg: Message, idx: number) => (
            <div
              key={idx}
              className={`flex gap-3 ${msg.role === "user" ? "justify-end" : "justify-start"} animate-in fade-in slide-in-from-bottom-4 duration-300`}
            >
              {msg.role === "assistant" && (
                <div className="flex-shrink-0 w-8 h-8 rounded-full bg-gradient-to-br from-blue-500 to-indigo-600 flex items-center justify-center shadow-md">
                  <Bot className="h-4 w-4 text-white" />
                </div>
              )}
              <div className="flex flex-col gap-1 max-w-[75%] md:max-w-[65%]">
                <div
                  className={`rounded-2xl px-4 py-3 shadow-sm ${
                    msg.role === "user"
                      ? "bg-gradient-to-br from-blue-600 to-indigo-600 text-white rounded-tr-sm"
                      : "bg-white dark:bg-slate-800 text-slate-800 dark:text-slate-200 border border-slate-200 dark:border-slate-700 rounded-tl-sm"
                  }`}
                >
                  {msg.content ? (
                    <div className="text-sm leading-relaxed">
                      <MessageContent content={msg.content} />
                    </div>
                  ) : (
                    <div className="flex gap-1">
                      <span className="w-2 h-2 bg-slate-400 rounded-full animate-bounce" style={{ animationDelay: "0ms" }} />
                      <span className="w-2 h-2 bg-slate-400 rounded-full animate-bounce" style={{ animationDelay: "150ms" }} />
                      <span className="w-2 h-2 bg-slate-400 rounded-full animate-bounce" style={{ animationDelay: "300ms" }} />
                    </div>
                  )}
                </div>
                {msg.timestamp && (
                  <span className={`text-xs text-slate-500 dark:text-slate-400 px-2 ${msg.role === "user" ? "text-right" : "text-left"}`}>
                    {formatTime(msg.timestamp)}
                  </span>
                )}
              </div>
              {msg.role === "user" && (
                <div className="flex-shrink-0 w-8 h-8 rounded-full bg-gradient-to-br from-slate-400 to-slate-600 flex items-center justify-center shadow-md">
                  <User className="h-4 w-4 text-white" />
                </div>
              )}
            </div>
          ))
        )}
        {isStreaming && messages.length > 0 && messages[messages.length - 1]?.content === "" && (
          <div className="flex gap-3 justify-start animate-in fade-in">
            <div className="flex-shrink-0 w-8 h-8 rounded-full bg-gradient-to-br from-blue-500 to-indigo-600 flex items-center justify-center shadow-md">
              <Bot className="h-4 w-4 text-white" />
            </div>
            <div className="bg-white dark:bg-slate-800 rounded-2xl rounded-tl-sm px-4 py-3 shadow-sm border border-slate-200 dark:border-slate-700">
              <div className="flex gap-1">
                <span className="w-2 h-2 bg-blue-500 rounded-full animate-bounce" style={{ animationDelay: "0ms" }} />
                <span className="w-2 h-2 bg-blue-500 rounded-full animate-bounce" style={{ animationDelay: "150ms" }} />
                <span className="w-2 h-2 bg-blue-500 rounded-full animate-bounce" style={{ animationDelay: "300ms" }} />
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Modern Input Area */}
      <div className="border-t border-slate-200/80 dark:border-slate-700/80 bg-white/80 dark:bg-slate-800/80 backdrop-blur-lg">
        <div className="px-4 py-4">
          <form onSubmit={handleSubmit} className="flex items-end gap-3">
            <div className="flex-1 relative">
              <textarea
                ref={inputRef}
                value={message}
                onChange={(e: React.ChangeEvent<HTMLTextAreaElement>) => setMessage(e.target.value)}
                onKeyDown={(e: React.KeyboardEvent<HTMLTextAreaElement>) => {
                  if (e.key === "Enter" && !e.shiftKey) {
                    e.preventDefault();
                    if (message.trim() && !isStreaming) {
                      const form = e.currentTarget.closest("form");
                      if (form) {
                        const submitEvent = new Event("submit", { bubbles: true, cancelable: true });
                        form.dispatchEvent(submitEvent);
                      }
                    }
                  }
                }}
                placeholder="Type your message... (Shift+Enter for new line)"
                rows={1}
                className="w-full px-4 py-3 pr-12 bg-white dark:bg-slate-900 border border-slate-300 dark:border-slate-600 rounded-2xl focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none text-sm text-slate-800 dark:text-slate-200 placeholder-slate-400 dark:placeholder-slate-500 shadow-sm"
                disabled={isStreaming}
              />
            </div>
            <button
              type="submit"
              disabled={!message.trim() || isStreaming}
              className="flex-shrink-0 w-11 h-11 rounded-full bg-gradient-to-br from-blue-600 to-indigo-600 text-white hover:from-blue-700 hover:to-indigo-700 disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center shadow-lg hover:shadow-xl transition-all duration-200 disabled:hover:shadow-lg"
            >
              {isStreaming ? (
                <Loader2 className="h-5 w-5 animate-spin" />
              ) : (
                <Send className="h-5 w-5" />
              )}
            </button>
          </form>
          <p className="text-xs text-slate-500 dark:text-slate-400 mt-2 px-2">
            CloudGuardian can help with DevOps tasks, infrastructure management, and automation.
          </p>
        </div>
      </div>
    </div>
  );
}
