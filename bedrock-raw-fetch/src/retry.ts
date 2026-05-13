import { RetryOptions } from "./types";
import { log } from "./utils/log";

const DEFAULT_OPTS: RetryOptions = { maxAttempts: 3, baseDelayMs: 250 };

function delay(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

function isTransient(err: unknown): boolean {
  if (!err || typeof err !== "object") return false;
  const e = err as { name?: string; $metadata?: { httpStatusCode?: number } };
  if (e.name === "ThrottlingException" || e.name === "ServiceUnavailableException") return true;
  const status = e.$metadata?.httpStatusCode;
  return typeof status === "number" && status >= 500;
}

export async function withRetry<T>(
  op: () => Promise<T>,
  opts: Partial<RetryOptions> = {},
): Promise<T> {
  const merged: RetryOptions = { ...DEFAULT_OPTS, ...opts };
  let lastErr: unknown;
  for (let attempt = 1; attempt <= merged.maxAttempts; attempt += 1) {
    try {
      return await op();
    } catch (err) {
      lastErr = err;
      if (!isTransient(err) || attempt === merged.maxAttempts) throw err;
      const wait = merged.baseDelayMs * 2 ** (attempt - 1);
      log.warn("transient bedrock failure, retrying", { attempt, wait });
      await delay(wait);
    }
  }
  throw lastErr;
}
