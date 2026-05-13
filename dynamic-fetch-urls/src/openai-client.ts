// Hand-crafted test case for A2: template-literal URL with same-file const.
// The scanner should fold OPENAI_BASE and attribute the fetch to "openai".

const OPENAI_BASE = "https://api.openai.com";

export async function chatCompletion(prompt: string): Promise<unknown> {
  const r = await fetch(`${OPENAI_BASE}/v1/chat/completions`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      model: "gpt-4o-mini",
      messages: [{ role: "user", content: prompt }],
    }),
  });
  return r.json();
}

export async function embedText(text: string): Promise<unknown> {
  const r = await fetch(`${OPENAI_BASE}/v1/embeddings`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      model: "text-embedding-3-small",
      input: text,
    }),
  });
  return r.json();
}
