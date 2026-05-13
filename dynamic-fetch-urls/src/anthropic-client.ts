// Hand-crafted test case for A2: template-literal URL with same-file const.
// The scanner should fold ANTHROPIC_BASE and attribute the fetch to "anthropic".

const ANTHROPIC_BASE = "https://api.anthropic.com";

export async function complete(prompt: string): Promise<unknown> {
  const r = await fetch(`${ANTHROPIC_BASE}/v1/messages`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      model: "claude-3-5-haiku-20241022",
      max_tokens: 1024,
      messages: [{ role: "user", content: prompt }],
    }),
  });
  return r.json();
}

export async function countTokens(prompt: string): Promise<unknown> {
  // Distinct URL path so the scanner emits a separate endpoint entry.
  const r = await fetch(`${ANTHROPIC_BASE}/v1/messages/count_tokens`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      model: "claude-3-5-haiku-20241022",
      messages: [{ role: "user", content: prompt }],
    }),
  });
  return r.json();
}
