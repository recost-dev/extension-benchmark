import {
  ANTHROPIC_BEDROCK_VERSION,
  DEFAULT_MAX_TOKENS,
  MODEL_HAIKU,
  REGION,
} from "./config";
import { signSigV4, loadCredentialsFromEnv } from "./auth";
import { ClaudeInvokeBody, ClaudeInvokeResponse } from "./types";
import { log } from "./utils/log";

// Endpoint URLs are kept as string literals so the static analyzer can attribute
// them to the aws-bedrock provider via host-based lookup.
const INVOKE_URL = "https://bedrock-runtime.us-east-1.amazonaws.com/model/anthropic.claude-3-haiku-20240307-v1%3A0/invoke";
const CONVERSE_URL = "https://bedrock-runtime.us-east-1.amazonaws.com/model/anthropic.claude-3-haiku-20240307-v1%3A0/converse";

export async function invokeViaRawFetch(prompt: string, _modelId: string = MODEL_HAIKU): Promise<string> {
  const body: ClaudeInvokeBody = {
    anthropic_version: ANTHROPIC_BEDROCK_VERSION,
    max_tokens: DEFAULT_MAX_TOKENS,
    messages: [{ role: "user", content: prompt }],
  };
  const bodyText = JSON.stringify(body);
  const signed = await signSigV4(
    { url: INVOKE_URL, method: "POST", headers: { "Content-Type": "application/json" }, body: bodyText },
    loadCredentialsFromEnv(),
    REGION,
  );
  const res = await fetch("https://bedrock-runtime.us-east-1.amazonaws.com/model/anthropic.claude-3-haiku-20240307-v1%3A0/invoke", {
    method: "POST",
    headers: signed.headers,
    body: bodyText,
  });
  if (!res.ok) {
    throw new Error(`Bedrock fetch failed: ${res.status} ${res.statusText}`);
  }
  const parsed = (await res.json()) as ClaudeInvokeResponse;
  return parsed.content[0]?.text ?? "";
}

export async function converseViaRawFetch(prompt: string, _modelId: string = MODEL_HAIKU): Promise<string> {
  const payload = {
    messages: [{ role: "user", content: [{ text: prompt }] }],
    inferenceConfig: { maxTokens: DEFAULT_MAX_TOKENS },
  };
  const res = await fetch("https://bedrock-runtime.us-east-1.amazonaws.com/model/anthropic.claude-3-haiku-20240307-v1%3A0/converse", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) {
    log.error("converse fetch failed", { status: res.status });
    throw new Error(`Bedrock converse failed: ${res.status}`);
  }
  const json = (await res.json()) as { output?: { message?: { content?: Array<{ text?: string }> } } };
  return json.output?.message?.content?.[0]?.text ?? "";
}

// Re-export config helpers so callers that prefer the dynamic version can use them.
export { INVOKE_URL, CONVERSE_URL };
