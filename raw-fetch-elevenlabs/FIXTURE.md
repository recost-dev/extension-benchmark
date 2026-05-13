# raw-fetch-elevenlabs

Hand-crafted fixture for the A7 detection surface — raw `fetch("https://api.elevenlabs.io/...")` calls where the provider is attributed via host classification and the method signature is recovered via URL-path lookup (`lookupByUrlPath` in the fingerprint registry).

**Source:** Hand-written (not vendored).
**License:** Same as `extension-benchmark` repo.
**Scope:** 1 file, 3 endpoints. Tests:
- `src/tts-service.ts:6` — `fetch(\`https://api.elevenlabs.io/v1/text-to-speech/${voiceId}/stream\`)` → must attribute `elevenlabs`. Template-literal `${voiceId}` is a runtime value (not foldable), so the scanner reports a parameterized URL (`/v1/text-to-speech/:param/stream`) and falls back to `method: "POST"` from the options object; URL-path lookup against the parameterized path does not match the static fingerprint table, so `methodSignature` is `null`.
- `src/tts-service.ts:21` — `fetch("https://api.elevenlabs.io/v1/speech-to-text")` → must attribute `elevenlabs`; URL-path lookup succeeds, so scanner emits `methodSignature: "fetch"`.
- `src/tts-service.ts:30` — `fetch("https://api.elevenlabs.io/v1/voices")` → must attribute `elevenlabs`; URL-path lookup succeeds (free per fingerprint), scanner emits `methodSignature: "fetch"`.

**Why this fixture exists:** A7 (PR #104) added `urlPathKey` entries to `elevenlabs.json` so raw-fetch calls get a real cost via `lookupByUrlPath` instead of falling through to a $0.0001 stub. The corpus had no raw fetch to ElevenLabs, so A7 shipped with Δ +0.00pp on D1. This fixture gates against regressions of A7's host-classification + cost path.

**Annotation notes:** The benchmark runner uses `methodSignature ?? method`. The `expected.json` `method` value reflects what the scanner emits for each line: `"POST"` for the parameterized text-to-speech URL (line 6) and `"fetch"` for the two literal URLs (lines 21, 30) where A7's URL-path lookup succeeds.
