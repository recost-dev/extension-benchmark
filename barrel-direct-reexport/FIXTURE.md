# barrel-direct-reexport

Hand-crafted fixture for the A3 detection surface — a direct named barrel re-export (`export { ask } from "./api"`). The consumer imports through `index.ts`; the scanner must resolve the re-export and attribute the consumer's call to `openai`.

**Source:** Hand-written (not vendored from any upstream OSS repo). Adapted from `extension/src/test/fixtures/a3-a5/barrel-direct`.
**License:** Same as `extension-benchmark` repo (derivative test inputs, not vendored).
**Scope:** 3 files, OpenAI SDK (`client.chat.completions.create`). Tests A3 direct-named re-export resolution.

## Expected detections

- `src/api.ts:6` — leaf `client.chat.completions.create` (provider `openai`).
- `src/consumer.ts:4` — `ask(q)` resolved to `openai` across the barrel (1 hop through `index.ts`).

## Why this fixture exists

A3 (recost-dev/extension#110) added barrel re-export resolution, but before this fixture the corpus exercised no barrel pattern, so the recall gain was unmeasurable per-pattern. This fixture gates against A3 regressions on the direct-named-re-export shape — if A3 breaks, the `consumer.ts:4` attribution disappears and detection recall drops.

## Annotation notes

Lines/methods in `expected.json` were taken from `dist/cli/scan.js <fixture>/src --format json`. The scanner emits one endpoint group (provider `openai`, `methodSignature: "client.chat.completions.create"`) with two call sites — the leaf (`api.ts:6`, 0 hops) and the barrel-resolved consumer call (`consumer.ts:4`, 1 hop). `expected.json` uses the short `chat.completions.create`, which the benchmark's `methodsEquivalent` suffix-matches against the full receiver chain.
