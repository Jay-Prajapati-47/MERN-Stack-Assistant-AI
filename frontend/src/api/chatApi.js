import axios from "axios";

const chatApi = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "",
  timeout: 45000,
});

export async function askMernAssistant(question) {
  console.log("[chatApi] sending question:", question);
  const response = await chatApi.post("/api/chat", { question });
  console.log("[chatApi] received reply:", response.data.reply);
  return response.data.reply;
}
