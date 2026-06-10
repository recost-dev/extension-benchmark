# factory-in-file

Hand-crafted fixture for the A5 detection surface — a same-file factory (`function makeClient(): OpenAI { return new OpenAI(); }`) whose returned client is consumed in the same module. The scanner must use the factory's return type to attribute `client.chat.completions.create` to `openai`.

**Source:** Hand-written. In-file variant of `extension/src/test/fixtures/a5/factory-direct`.
**License:** Same as `extension-benchmark` repo (derivative test inputs, not vendored).
**Scope:** 1 file, OpenAI SDK. Tests A5 factory-return-type attribution within a single module.

## Expected detections

- `src/client.ts:10` — `client.chat.completions.create`, where `client = makeClient()` (provider `openai`, same-file origin).

## Why this fixture exists

A5 (recost-dev/extension#110) added factory-return attribution. The unit suite covers only the *cross-file* factory case, and that case is currently invisible to the benchmark — its single cross-file-origin call is dropped during endpoint aggregation (see the dropped `factory-cross-file` fixture note in `docs/superpowers/plans/2026-06-10-issue-7-barrel-factory-di-fixtures.md`). The **in-file** factory keeps a same-file origin, so its endpoint survives aggregation and is benchmark-visible. This fixture therefore measures A5 factory-return attribution through the gate.

## Annotation notes

Line/method taken from the scanner CLI output: one `openai` endpoint at `client.ts:10` (0 hops, `crossFileOrigin: null`). `expected.json` uses the short SDK chain, suffix-matched by the benchmark.
