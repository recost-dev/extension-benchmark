import { invokeClaude, converseWithClaude } from "./bedrock-client";
import { MODEL_HAIKU, MODEL_SONNET, DEFAULT_MAX_TOKENS } from "./config";
import { withRetry } from "./retry";

const SUMMARIZE_INSTRUCTIONS =
  "Summarize the following text in 2-3 sentences, preserving key facts:";

export async function summarizeShort(text: string): Promise<string> {
  const prompt = `${SUMMARIZE_INSTRUCTIONS}\n\n${text}`;
  return withRetry(() => invokeClaude(prompt, MODEL_HAIKU));
}

export async function summarizeLong(text: string): Promise<string> {
  return withRetry(() =>
    converseWithClaude({
      modelId: MODEL_SONNET,
      messages: [
        {
          role: "user",
          content: [{ text: `${SUMMARIZE_INSTRUCTIONS}\n\n${text}` }],
        },
      ],
      inferenceConfig: { maxTokens: DEFAULT_MAX_TOKENS, temperature: 0.2 },
    }),
  );
}
