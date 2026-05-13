// Hand-crafted test case for A7: raw fetch to ElevenLabs API.
// The scanner attributes provider="elevenlabs" via host classification;
// A7 then resolves a method signature via lookupByUrlPath for cost estimation.

export async function speak(text: string, voiceId: string): Promise<ArrayBuffer> {
  const r = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${voiceId}/stream`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "xi-api-key": process.env.ELEVENLABS_API_KEY ?? "",
    },
    body: JSON.stringify({
      text,
      voice_settings: { stability: 0.5, similarity_boost: 0.5 },
    }),
  });
  return r.arrayBuffer();
}

export async function transcribe(audio: Blob): Promise<unknown> {
  const r = await fetch("https://api.elevenlabs.io/v1/speech-to-text", {
    method: "POST",
    headers: { "xi-api-key": process.env.ELEVENLABS_API_KEY ?? "" },
    body: audio,
  });
  return r.json();
}

export async function listVoices(): Promise<unknown> {
  const r = await fetch("https://api.elevenlabs.io/v1/voices");
  return r.json();
}
