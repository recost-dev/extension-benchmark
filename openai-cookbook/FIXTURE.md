# openai-cookbook fixture

**Source:** https://github.com/openai/openai-cookbook @ 038fadbfa006049554dee07f984b11ed14ffde1c
**Commit date:** 2026-05-12T21:27:51-04:00
**License:** MIT (upstream LICENSE copied to `openai-cookbook/LICENSE`)
**Scope:** Canonical OpenAI SDK chains — `chat.completions.create`, `embeddings.create`, `images.generate`, `images.edit`, function calling, streaming. Baseline detection target: vanilla SDK usage with minimal indirection. Pairs with A6 / object-literal false-positive testing.

## Files vendored

- `src/chat_completions_basic.py` — from `examples/How_to_format_inputs_to_ChatGPT_models.ipynb`; three vanilla `client.chat.completions.create` calls (system+user, system+user, few-shot conversation).
- `src/chat_completions_function_calling.py` — from `examples/How_to_call_functions_with_chat_models.ipynb`; tool/function calling — forced tool choice, parallel tool calls, and the "loop back tool result" follow-up call inside an `if tool_calls:` branch.
- `src/embeddings_long_inputs.py` — from `examples/Embedding_long_inputs.ipynb`; `client.embeddings.create` wrapped in `tenacity` retry, used in a chunking helper (`len_safe_get_embedding` calls `get_embedding` in a `for chunk in ...` loop).
- `src/get_embeddings_from_dataset.py` — from `examples/Get_embeddings_from_dataset.ipynb`; `client.embeddings.create` called once per dataframe row via `df.combined.apply(...)` (`get_embedding` from `utils/embeddings_utils.py` inlined so the call site lives in this file).
- `src/image_generation.py` — from `examples/Generate_Images_With_GPT_Image.ipynb`; three `client.images.generate` calls (basic, custom params, transparent background) and two `client.images.edit` calls (multi-image edit + masked edit).
- `src/streaming.py` — from `examples/How_to_stream_completions.ipynb`; one non-streaming `client.chat.completions.create` plus three streaming variants (`stream=True`, with `stream_options={"include_usage": True}`).

All six files were extracted from `.ipynb` notebooks by taking code cells in order and stripping markdown / output cells; cookbook narrative was discarded. Recorded original source is the corresponding `.ipynb` path. A few cells were tightened for brevity (e.g. abbreviating an image prompt, removing unused `pretty_print_conversation` helper) but every API call site is preserved verbatim from upstream.

## Why this fixture exists

`openai-cookbook` is the canonical reference for "how everyone holds an OpenAI client", so it's the right baseline for the foundation parser. The fixture exercises the four most common SDK surfaces (chat, embeddings, images, streaming) plus the tool-calling control flow, in their idiomatic forms with little indirection. It pairs with the A6 / object-literal false-positive work because cookbook code is dense with dict literals (tool definitions, message arrays, image params) that must NOT be misread as HTTP calls. Findings are intentionally empty — cookbook samples don't N+1 in the way the detector targets, and we'd rather have a zero-finding baseline than manufacture borderline labels.
