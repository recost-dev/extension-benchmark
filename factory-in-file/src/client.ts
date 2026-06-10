import OpenAI from "openai";

function makeClient(): OpenAI {
  return new OpenAI();
}

const client = makeClient();

export async function ask(prompt: string): Promise<string> {
  const r = await client.chat.completions.create({
    model: "gpt-4o-mini",
    messages: [{ role: "user", content: prompt }],
  });
  return r.choices[0].message.content ?? "";
}
