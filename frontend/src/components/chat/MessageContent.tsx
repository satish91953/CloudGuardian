"use client";

import { useState } from "react";
import { Copy, Check } from "lucide-react";

interface MessageContentProps {
  content: string;
}

export function MessageContent({ content }: MessageContentProps) {
  const [copiedIndex, setCopiedIndex] = useState<number | null>(null);

  const copyToClipboard = async (text: string, index: number) => {
    try {
      await navigator.clipboard.writeText(text);
      setCopiedIndex(index);
      setTimeout(() => setCopiedIndex(null), 2000);
    } catch (err) {
      console.error("Failed to copy:", err);
    }
  };

  // Parse content to extract code blocks and regular text
  const parseContent = (text: string) => {
    const parts: Array<{ type: "text" | "code"; content: string; language?: string }> = [];
    const codeBlockRegex = /```(\w+)?\n([\s\S]*?)```/g;
    let lastIndex = 0;
    let match: RegExpExecArray | null;

    while ((match = codeBlockRegex.exec(text)) !== null) {
      // Add text before code block
      if (match.index > lastIndex) {
        const textContent = text.substring(lastIndex, match.index).trim();
        if (textContent) {
          parts.push({ type: "text", content: textContent });
        }
      }

      // Add code block
      const language = match[1] || "bash";
      const codeContent = match[2].trim();
      parts.push({ type: "code", content: codeContent, language });

      lastIndex = match.index + match[0].length;
    }

    // Add remaining text
    if (lastIndex < text.length) {
      const textContent = text.substring(lastIndex).trim();
      if (textContent) {
        parts.push({ type: "text", content: textContent });
      }
    }

    // If no code blocks found, return entire content as text
    if (parts.length === 0) {
      parts.push({ type: "text", content: text });
    }

    return parts;
  };

  const parts = parseContent(content);

  return (
    <div className="space-y-3">
      {parts.map((part, index) => {
        if (part.type === "code") {
          const isCopied = copiedIndex === index;
          return (
            <div key={index} className="relative group">
              <div className="bg-slate-900 dark:bg-slate-950 rounded-lg border border-slate-700 dark:border-slate-800 overflow-hidden">
                {/* Code block header */}
                <div className="flex items-center justify-between px-4 py-2 bg-slate-800 dark:bg-slate-900 border-b border-slate-700 dark:border-slate-800">
                  <span className="text-xs font-mono text-slate-400 dark:text-slate-500 uppercase">
                    {part.language || "code"}
                  </span>
                  <button
                    onClick={() => copyToClipboard(part.content, index)}
                    className="flex items-center gap-1.5 px-2 py-1 text-xs text-slate-400 hover:text-slate-200 dark:text-slate-500 dark:hover:text-slate-300 transition-colors"
                    title="Copy code"
                  >
                    {isCopied ? (
                      <>
                        <Check className="h-3.5 w-3.5" />
                        <span>Copied!</span>
                      </>
                    ) : (
                      <>
                        <Copy className="h-3.5 w-3.5" />
                        <span>Copy</span>
                      </>
                    )}
                  </button>
                </div>
                {/* Code content */}
                <pre className="p-4 overflow-x-auto">
                  <code className="text-sm font-mono text-slate-100 dark:text-slate-200 whitespace-pre">
                    {part.content}
                  </code>
                </pre>
              </div>
            </div>
          );
        } else {
          // Render text with markdown-like formatting
          const lines = part.content.split("\n");
          return (
            <div key={index} className="space-y-2">
              {lines.map((line, lineIndex) => {
                // Check for numbered lists
                const numberedListMatch = line.match(/^(\d+)\.\s+(.+)$/);
                if (numberedListMatch) {
                  return (
                    <div key={lineIndex} className="flex gap-3">
                      <span className="text-slate-500 dark:text-slate-400 font-medium flex-shrink-0">
                        {numberedListMatch[1]}.
                      </span>
                      <div className="flex-1">
                        <strong className="text-slate-800 dark:text-slate-200">
                          {numberedListMatch[2].split(":")[0]}:
                        </strong>
                        {numberedListMatch[2].includes(":") && (
                          <span className="text-slate-600 dark:text-slate-400">
                            {numberedListMatch[2].substring(numberedListMatch[2].indexOf(":") + 1)}
                          </span>
                        )}
                      </div>
                    </div>
                  );
                }
                // Check for bold text (**text**)
                const boldMatch = line.match(/\*\*(.+?)\*\*/);
                if (boldMatch) {
                  const parts = line.split(/\*\*(.+?)\*\*/);
                  return (
                    <p key={lineIndex} className="text-slate-700 dark:text-slate-300">
                      {parts.map((part, i) =>
                        i % 2 === 1 ? (
                          <strong key={i} className="text-slate-900 dark:text-slate-100">
                            {part}
                          </strong>
                        ) : (
                          <span key={i}>{part}</span>
                        )
                      )}
                    </p>
                  );
                }
                // Regular text
                return (
                  <p key={lineIndex} className="text-slate-700 dark:text-slate-300">
                    {line || "\u00A0"}
                  </p>
                );
              })}
            </div>
          );
        }
      })}
    </div>
  );
}

