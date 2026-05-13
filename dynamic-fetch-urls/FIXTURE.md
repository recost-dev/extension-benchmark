# dynamic-fetch-urls

Hand-crafted fixture for the A2 detection surface — `fetch(\`${BASE}/path\`)` where `BASE` is a same-file string const. The scanner folds the constant and attributes the call to the correct provider via host classification.

**Source:** Hand-written (not vendored from any upstream OSS repo).
**License:** Same as `extension-benchmark` repo (the snippets are derivative test inputs, not vendored).
**Scope:** 2 files, 4 endpoints. Tests:
- `src/openai-client.ts:7` — `fetch(\`${OPENAI_BASE}/v1/chat/completions\`)` → must attribute `openai` after constant folding (A2)
- `src/openai-client.ts:19` — `fetch(\`${OPENAI_BASE}/v1/embeddings\`)` → must attribute `openai`
- `src/anthropic-client.ts:7` — `fetch(\`${ANTHROPIC_BASE}/v1/messages\`)` → must attribute `anthropic` after constant folding (A2)
- `src/anthropic-client.ts:21` — `fetch(\`${ANTHROPIC_BASE}/v1/messages/count_tokens\`)` → must attribute `anthropic`

**Why this fixture exists:** Pre-2026-05-13, the corpus had no examples of template-literal `fetch` URLs. A2 (PR #103) shipped same-file const folding with Δ +0.00pp on the corpus because nothing exercised this pattern. This fixture gates against regressions of A2's behavior.

**Annotation notes:** The scanner emits `methodSignature: null` for these regex-matched fetches and `method: "POST"` derived from the options object. The benchmark runner uses `methodSignature ?? method`, so the `expected.json` `method` field is `"POST"`.

**Scope notes:**
- The two distinct anthropic URL paths (`/v1/messages` and `/v1/messages/count_tokens`) are intentional — the scanner groups endpoints by URL and would otherwise collapse two calls into one entry.
- A2 v1 (`src/scanner/constant-fold.ts`) only resolves bare-identifier references when the referenced const is a plain single-line string literal. Bare-identifier `fetch(URL, { options })` calls are not exercised by this fixture because (a) the regex pattern for `fetch(IDENT)` only matches single-arg calls and (b) AST-emitted URL folding is out of scope for A2 v1. Adding coverage for that path requires a future A2 follow-up.
