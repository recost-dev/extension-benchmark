# barrel-aliased-reexport

Hand-crafted fixture for the A3 detection surface — an **aliased** barrel re-export (`export { _internalAsk as ask } from "./api"`). The scanner must follow the rename and attribute the consumer's `ask(q)` call to `openai`.

**Source:** Hand-written. Adapted from `extension/src/test/fixtures/a3-a5/barrel-aliased`.
**License:** Same as `extension-benchmark` repo (derivative test inputs, not vendored).
**Scope:** 3 files, OpenAI SDK. Tests A3 aliased-re-export (`x as y`) resolution.

## Expected detections

- `src/api.ts:6` — leaf `client.chat.completions.create` in `_internalAsk` (provider `openai`).
- `src/consumer.ts:4` — `ask(q)` resolved to `openai` through the alias (1 hop through `index.ts`).

## Why this fixture exists

Aliased re-exports rename the binding between the leaf module and the consumer; this fixture gates A3's ability to track the rename. No corpus fixture exercised it before.

## Annotation notes

Lines/methods taken from the scanner CLI output (one `openai` endpoint group, two call sites: `api.ts:6` 0 hops, `consumer.ts:4` 1 hop). `expected.json` uses the short SDK chain, suffix-matched by the benchmark.
