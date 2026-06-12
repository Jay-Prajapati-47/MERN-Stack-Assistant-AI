import { useEffect, useMemo, useRef, useState } from "react";
import { askMernAssistant } from "../api/chatApi";

const STORAGE_KEY = "mern-assistant-chat";

export const initialMessages = [
  {
    id: crypto.randomUUID(),
    role: "assistant",
    content:
      "Hi, I am your MERN Stack mentor. Ask me about MongoDB, Express, React, Node, APIs, authentication, deployment, GitHub, or project architecture.",
  },
];

export function useChat() {
  const [messages, setMessages] = useState(() => {
    const saved = localStorage.getItem(STORAGE_KEY);
    return saved ? JSON.parse(saved) : initialMessages;
  });
  const [input, setInput] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");
  const listRef = useRef(null);

  const canSend = useMemo(
    () => input.trim().length >= 3 && !isLoading,
    [input, isLoading],
  );

  useEffect(() => {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(messages));
  }, [messages]);

  useEffect(() => {
    listRef.current?.scrollTo({
      top: listRef.current.scrollHeight,
      behavior: "smooth",
    });
  }, [messages, isLoading]);

  async function sendMessage(event) {
    event.preventDefault();
    const question = input.trim();

    if (question.length < 3) {
      setError("Please enter a MERN Stack question.");
      return;
    }

    setMessages((current) => [
      ...current,
      { id: crypto.randomUUID(), role: "user", content: question },
    ]);
    setInput("");
    setError("");
    setIsLoading(true);

    try {
      const reply = await askMernAssistant(question);
      setMessages((current) => [
        ...current,
        { id: crypto.randomUUID(), role: "assistant", content: reply },
      ]);
    } catch (err) {
      const detail =
        err.response?.data?.detail ||
        "Network or AI service error. Please try again.";
      setError(detail);
      setMessages((current) => [
        ...current,
        { id: crypto.randomUUID(), role: "assistant", content: detail },
      ]);
    } finally {
      setIsLoading(false);
    }
  }

  function resetChat() {
    setMessages(initialMessages);
    setError("");
  }

  return {
    canSend,
    error,
    input,
    isLoading,
    listRef,
    messages,
    resetChat,
    sendMessage,
    setInput,
    setError,
  };
}
