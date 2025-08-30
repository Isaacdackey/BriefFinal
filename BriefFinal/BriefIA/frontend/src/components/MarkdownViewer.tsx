import React from "react";
import { marked } from "marked";

export function MarkdownViewer({ markdown }: { markdown: string }) {
  const html = React.useMemo(() => marked.parse(markdown ?? ""), [markdown]);
  return (
    <div
      className="prose prose-invert max-w-none prose-headings:text-gray-100 prose-p:text-gray-300 prose-strong:text-white prose-ul:text-gray-300 prose-ol:text-gray-300"
      dangerouslySetInnerHTML={{ __html: html as string }}
    />
  );
}