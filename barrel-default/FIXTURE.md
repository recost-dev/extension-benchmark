# barrel-default

Hand-crafted fixture for the A3 detection surface — a **default** re-export (`export { default } from "./api"`) consumed via a default import. The scanner must thread the default binding through the barrel and attribute the consumer's call to `openai`.

**Source:** Hand-written. Adapted from `extension/src/test/fixtures/a3-a5/barrel-default`.
**License:** Same as `extension-benchmark` repo (derivative test inputs, not vendored).
**Scope:** 3 files, OpenAI SDK. Tests A3 default-export re-export + default-import threading.

## Expected detections

- `src/api.ts:6` — leaf `client.chat.completions.create` in the `export default` function (provider `openai`).
- `src/consumer.ts:4` — default-imported `ask(q)` resolved to `openai` (1 hop through `index.ts`).

## Why this fixture exists

Default exports have no stable name to track across the barrel; this fixture gates A3's default-binding threading. No corpus fixture exercised it before.

## Annotation notes

Lines/methods taken from the scanner CLI output (one `openai` endpoint group, two call sites: `api.ts:6` 0 hops, `consumer.ts:4` 1 hop). `expected.json` uses the short SDK chain, suffix-matched by the benchmark.
