import {
  Bot,
  Github,
  Loader2,
  RefreshCcw,
  Send,
  Trash2,
  UserRound,
} from "lucide-react";
import { useChat } from "../hooks/useChat";
import React from "react";

const starterPrompts = [
  "What is React?",
  "Explain JWT authentication in MERN.",
  "What is Express middleware?",
  "How to connect React with Node.js backend?",
  "Explain MongoDB schema in Mongoose.",
];

function ChatPage() {
  const {
    canSend,
    error,
    input,
    isLoading,
    listRef,
    messages,
    resetChat,
    sendMessage,
    setError,
    setInput,
  } = useChat();

  function usePrompt(prompt) {
    setInput(prompt);
    setError("");
  }

  function handleComposerKeyDown(event) {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();

      if (canSend) {
        sendMessage(event);
      }
    }
  }

  return (
    <main className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-mark">
            <Bot size={24} aria-hidden="true" />
          </div>
          <div>
            <h1>MERN Stack Assistant AI</h1>
            <p>Focused mentor for MERN developers</p>
          </div>
        </div>

        <section className="panel">
          <h2>Allowed Topics</h2>
          <div className="topic-grid">
            {[
              "MongoDB",
              "Express",
              "React",
              "Node",
              "APIs",
              "JWT",
              "Deployment",
              "GitHub",
            ].map((topic) => (
              <span key={topic}>{topic}</span>
            ))}
          </div>
        </section>

        <section className="panel">
          <h2>Example Prompts</h2>
          <div className="prompt-list">
            {starterPrompts.map((prompt) => (
              <button
                key={prompt}
                type="button"
                onClick={() => usePrompt(prompt)}
              >
                {prompt}
              </button>
            ))}
          </div>
        </section>
      </aside>

      <section className="chat-area">
        <header className="chat-header">
          <div>
            <p className="eyebrow">Domain-specific chatbot</p>
            <h2>MERN mentor chat</h2>
          </div>
          <button
            type="button"
            className="icon-button"
            onClick={resetChat}
            aria-label="Clear chat"
          >
            <Trash2 size={19} aria-hidden="true" />
          </button>
        </header>

        <div className="messages" ref={listRef}>
          {messages.map((message) => (
            <article key={message.id} className={`message ${message.role}`}>
              <div className="avatar">
                {message.role === "assistant" ? (
                  <Bot size={18} aria-hidden="true" />
                ) : (
                  <UserRound size={18} aria-hidden="true" />
                )}
              </div>
              <p>{message.content}</p>
            </article>
          ))}

          {isLoading && (
            <article className="message assistant">
              <div className="avatar">
                <Loader2 size={18} className="spin" aria-hidden="true" />
              </div>
              <p>Thinking through the MERN answer...</p>
            </article>
          )}
        </div>

        {error && <div className="error-banner">{error}</div>}

        <form className="composer" onSubmit={sendMessage}>
          <textarea
            value={input}
            onChange={(event) => setInput(event.target.value)}
            onKeyDown={handleComposerKeyDown}
            placeholder="Ask a MERN question, for example: How do I build login with JWT?"
            rows={2}
            maxLength={2000}
          />
          <button type="submit" disabled={!canSend} aria-label="Send question">
            {isLoading ? (
              <Loader2 size={20} className="spin" />
            ) : (
              <Send size={20} />
            )}
          </button>
        </form>
      </section>
    </main>
  );
}

export default ChatPage;
