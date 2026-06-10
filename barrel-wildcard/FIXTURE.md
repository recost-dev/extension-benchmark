# barrel-wildcard

Hand-crafted fixture for the A3 detection surface — a wildcard barrel re-export (`export * from "./api"`). The scanner must enumerate the wildcard and attribute the consumer's `ask(q)` call to `openai`.

**Source:** Hand-written. Adapted from `extension/src/test/fixtures/a3-a5/barrel-wildcard`.
**License:** Same as `extension-benchmark` repo (derivative test inputs, not vendored).
**Scope:** 3 files, OpenAI SDK. Tests A3 wildcard (`export *`) re-export resolution.

## Expected detections

- `src/api.ts:6` — leaf `client.chat.completions.create` (provider `openai`).
- `src/consumer.ts:4` — `ask(q)` resolved to `openai` through the wildcard (1 hop through `index.ts`).

## Why this fixture exists

`export *` barrels hide the re-exported symbol names; this fixture gates A3's wildcard enumeration. No corpus fixture exercised it before.

## Annotation notes

Lines/methods taken from the scanner CLI output (one `openai` endpoint group, two call sites: `api.ts:6` 0 hops, `consumer.ts:4` 1 hop). `expected.json` uses the short SDK chain, suffix-matched by the benchmark.
