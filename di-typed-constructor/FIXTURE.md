# di-typed-constructor

Hand-crafted fixture for the A5 detection surface — dependency injection via a typed constructor parameter (`constructor(private readonly ai: OpenAI) {}`). The scanner must use the parameter's type annotation to attribute `this.ai.chat.completions.create` to `openai`.

**Source:** Hand-written. Adapted from `extension/src/test/fixtures/a5/di-constructor`.
**License:** Same as `extension-benchmark` repo (derivative test inputs, not vendored).
**Scope:** 1 file, OpenAI SDK. Tests A5 typed-constructor-parameter (DI) attribution.

## Expected detections

- `src/service.ts:7` — `this.ai.chat.completions.create`, where `this.ai` is typed `OpenAI` via the constructor (provider `openai`, same-file origin).

## Why this fixture exists

DI hands the client in as a typed parameter with no `new OpenAI()` in scope; this fixture gates A5's type-annotation-based attribution. No corpus fixture exercised it before.

## Annotation notes

Line/method taken from the scanner CLI output: one `openai` endpoint at `service.ts:7` (0 hops). The scanner emits `methodSignature: "this.ai.chat.completions.create"`; `expected.json` uses `chat.completions.create`, which the benchmark suffix-matches.
