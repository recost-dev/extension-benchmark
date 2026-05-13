export interface ClaudeMessage {
  role: "user" | "assistant";
  content: string;
}

export interface ClaudeInvokeBody {
  anthropic_version: string;
  max_tokens: number;
  messages: ClaudeMessage[];
  temperature?: number;
}

export interface ClaudeInvokeResponse {
  id: string;
  model: string;
  content: Array<{ type: string; text: string }>;
  stop_reason?: string;
  usage?: {
    input_tokens: number;
    output_tokens: number;
  };
}

export interface ConverseRequest {
  modelId: string;
  messages: Array<{ role: "user" | "assistant"; content: Array<{ text: string }> }>;
  inferenceConfig?: { maxTokens?: number; temperature?: number };
}

export interface RetryOptions {
  maxAttempts: number;
  baseDelayMs: number;
}
