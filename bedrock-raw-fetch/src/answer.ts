import { invokeViaRawFetch, converseViaRawFetch } from "./raw-fetch-client";
import { MODEL_HAIKU } from "./config";

const QA_INSTRUCTIONS =
  "Answer the user's question concisely. If unsure, say you don't know.";

export async function answerQuestion(question: string): Promise<string> {
  const prompt = `${QA_INSTRUCTIONS}\n\nQ: ${question}\nA:`;
  return invokeViaRawFetch(prompt, MODEL_HAIKU);
}

export async function answerViaConverse(question: string): Promise<string> {
  return converseViaRawFetch(`${QA_INSTRUCTIONS}\n\n${question}`, MODEL_HAIKU);
}
