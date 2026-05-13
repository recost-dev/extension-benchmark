# langchain-openai fixture

**Source:** https://github.com/langchain-ai/langchainjs @ ed9925b5563bb7b35da68c6fa619f781cc55b701
**Commit date:** 2026-05-11T23:04:49-07:00
**License:** MIT (upstream LICENSE preserved at `src/libs/langchain-openai/LICENSE`)
**Path rewrite:** Upstream lives at `libs/providers/langchain-openai/...`; we drop the `providers/` segment when vendoring, so files land under `src/libs/langchain-openai/...` here. Compare `src/libs/langchain-openai/src/<path>` in this fixture against `libs/providers/langchain-openai/src/<path>` in the upstream repo at the pinned SHA.
**Scope:** Wrapper-heavy OpenAI SDK usage from the LangChain integration. Tests the scanner's ability to detect leaf SDK call sites (`chat.completions.create`, `responses.create`, `embeddings.create`, `completions.create`, `images.generate`, `moderations.create`) deep inside multi-class inheritance chains (BaseChatOpenAI → ChatOpenAICompletions / ChatOpenAIResponses), and to optionally follow multi-hop helper chains (Runnable.invoke → ChatModel → SDK call) back to the underlying provider call.

## Files vendored

### LangChain OpenAI integration (`libs/langchain-openai/`)

- `src/libs/langchain-openai/LICENSE` — upstream MIT license for the integration package.
- `src/libs/langchain-openai/src/embeddings.ts` — `OpenAIEmbeddings` wrapper. Leaf SDK call: `this.client.embeddings.create(...)` inside `embeddingWithRetry`.
- `src/libs/langchain-openai/src/llms.ts` — legacy completions wrapper. Leaf SDK call: `this.client.completions.create(...)` inside `completionWithRetry`.
- `src/libs/langchain-openai/src/types.ts` — shared param types for the integration (no API calls).
- `src/libs/langchain-openai/src/chat_models/base.ts` — `BaseChatOpenAI` (abstract). Leaf SDK call: `this.client.moderations.create(...)` inside `moderateContent`. Also defines the multi-hop surface (`invoke`, `_generate`, `bindTools`, `withStructuredOutput`).
- `src/libs/langchain-openai/src/chat_models/completions.ts` — `ChatOpenAICompletions`. Leaf SDK calls: `this.client.chat.completions.parse(...)` and `this.client.chat.completions.create(...)` inside `completionWithRetry`.
- `src/libs/langchain-openai/src/chat_models/responses.ts` — `ChatOpenAIResponses`. Leaf SDK calls: `this.client.responses.parse(...)` and `this.client.responses.create(...)` inside `completionWithRetry`.
- `src/libs/langchain-openai/src/chat_models/index.ts` — `ChatOpenAI` facade that delegates to either `ChatOpenAICompletions` or `ChatOpenAIResponses` based on options (the public entry users actually instantiate).
- `src/libs/langchain-openai/src/azure/embeddings.ts` — `AzureOpenAIEmbeddings`. Leaf SDK call: `this.client.embeddings.create(...)` inside `embeddingWithRetry` (Azure-specific endpoint config layered on top).
- `src/libs/langchain-openai/src/tools/dalle.ts` — `DallEAPIWrapper` LangChain tool. Two leaf SDK calls to `this.client.images.generate(...)` — one inside a `Promise.all(Array.from({length: n}).map(...))` parallel batch, one inline.
- `src/libs/langchain-openai/src/utils/azure.ts` — `getEndpoint` / Azure endpoint resolution helpers (no API calls).
- `src/libs/langchain-openai/src/utils/client.ts` — `wrapOpenAIClientError` helper (no API calls).
- `src/libs/langchain-openai/src/utils/errors.ts` — error-class definitions (no API calls).
- `src/libs/langchain-openai/src/utils/misc.ts` — small helpers (no API calls).

### Examples (`examples/`)

- `src/examples/llms/openai.ts` — minimal wrapper example: `new OpenAI(...)` → `model.invoke(...)`. Tests whether the scanner can follow `model.invoke` → underlying `completions.create`.
- `src/examples/extraction/openai_tool_calling_extraction.ts` — `ChatPromptTemplate.pipe(model).pipe(parser)` chain → `chain.invoke(...)`. Multi-hop: `chain.invoke` → `Runnable` → `ChatOpenAI` → `chat.completions.create`.
- `src/examples/createAgent/tools.ts` — `createAgent({...})` → `agent.invoke(...)` (×2). Multi-hop through `createAgent` runnable.

## Why this fixture exists

LangChain is the most common wrapper layer in production Node/TS OpenAI codebases — when users adopt it, the actual `chat.completions.create` and `embeddings.create` calls are buried several class hierarchies deep behind `Runnable.invoke` indirection. This fixture lets the benchmark measure two distinct capabilities of the ReCost scanner:

1. **Direct SDK call detection inside class methods** — every leaf call (in `embeddings.ts`, `llms.ts`, `chat_models/*.ts`, `azure/embeddings.ts`, `tools/dalle.ts`) is a `this.client.<method>(...)` invocation inside an async retry wrapper, which is the dominant shape of real LangChain integrations.
2. **Optional cross-file / wrapper-chain resolution** — the `examples/` files only show wrapper invocations (`model.invoke`, `chain.invoke`, `agent.invoke`); we expect a perfect cross-file resolver to attribute those to OpenAI, but we do NOT annotate them as `must_detect` ground truth because they are stretch goals, not high-confidence leaf calls.

Endpoints in `expected.json` are restricted to the leaf SDK call sites — these are unambiguous true positives that any working scanner should detect.
