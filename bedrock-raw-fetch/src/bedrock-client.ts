import {
  BedrockRuntimeClient,
  InvokeModelCommand,
  ConverseCommand,
} from "@aws-sdk/client-bedrock-runtime";
import {
  ANTHROPIC_BEDROCK_VERSION,
  DEFAULT_MAX_TOKENS,
  MODEL_HAIKU,
  REGION,
} from "./config";
import { ClaudeInvokeBody, ClaudeInvokeResponse, ConverseRequest } from "./types";
import { fromJsonBytes, toJsonBytes } from "./utils/json";

const client = new BedrockRuntimeClient({ region: REGION });

export async function invokeClaude(prompt: string, modelId: string = MODEL_HAIKU): Promise<string> {
  const body: ClaudeInvokeBody = {
    anthropic_version: ANTHROPIC_BEDROCK_VERSION,
    max_tokens: DEFAULT_MAX_TOKENS,
    messages: [{ role: "user", content: prompt }],
  };
  const command = new InvokeModelCommand({
    modelId,
    contentType: "application/json",
    accept: "application/json",
    body: toJsonBytes(body),
  });
  const response = await client.send(command);
  const decoded = fromJsonBytes<ClaudeInvokeResponse>(response.body as Uint8Array);
  return decoded.content[0]?.text ?? "";
}

export async function converseWithClaude(req: ConverseRequest): Promise<string> {
  const command = new ConverseCommand({
    modelId: req.modelId,
    messages: req.messages,
    inferenceConfig: req.inferenceConfig,
  });
  const response = await client.send(command);
  const text = response.output?.message?.content?.[0]?.text;
  return text ?? "";
}

export function getBedrockClient(): BedrockRuntimeClient {
  return client;
}
