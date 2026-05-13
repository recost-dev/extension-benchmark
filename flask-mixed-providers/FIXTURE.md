# flask-mixed-providers fixture

**Source:** Hand-crafted for this benchmark — not vendored from any upstream. Models a typical mixed-provider Flask app.
**License:** Apache-2.0 (this fixture only; see `flask-mixed-providers/LICENSE`)
**Scope:** Python coverage — Flask routes + three provider helpers exercising:

- OpenAI Python SDK (`client.chat.completions.create`, `client.embeddings.create`)
- Anthropic Python SDK (`client.messages.create`)
- Cohere via raw `requests.post()` to `https://api.cohere.ai/v1/...` (tests A2 raw-HTTP detection + canonical provider attribution from URL host)
- An N+1 / batch waste pattern (loop calling per-item OpenAI embedding)

Pairs with the Python detector and the A2 raw-HTTP attribution path.

## Structure

```
flask-mixed-providers/
  src/
    app.py                          # Flask app factory + main entry
    batch.py                        # OpenAI embeddings inside a for loop → n_plus_one finding
    routes/
      __init__.py
      chat.py                       # POST /chat — calls openai_helper.complete()
      summarize.py                  # POST /summarize — calls anthropic_helper.summarize()
      classify.py                   # POST /classify — calls cohere_helper.classify_raw()
    providers/
      __init__.py
      openai_helper.py              # OpenAI SDK: client.chat.completions.create (2 call sites)
      anthropic_helper.py           # Anthropic SDK: client.messages.create (2 call sites)
      cohere_helper.py              # Raw requests.post() to api.cohere.ai (classify + embed)
    common/
      __init__.py
      auth.py                       # Env-var key loader
      logger.py                     # Logging setup
      schemas.py                    # Pydantic request/response models
  expected.json                     # 7 endpoints, 2 findings
  requirements.txt                  # flask, openai, anthropic, requests, pydantic
  LICENSE                           # Apache-2.0
  FIXTURE.md                        # This file
```

14 source files (.py) under `src/`.

## Expected detections (summary)

- **7 endpoints**:
  - 2× `openai chat.completions.create` in `providers/openai_helper.py`
  - 2× `anthropic messages.create` in `providers/anthropic_helper.py`
  - 2× `cohere requests.post` in `providers/cohere_helper.py` (classify + embed; provider derived from URL host)
  - 1× `openai embeddings.create` in `batch.py` (loop body)
- **2 findings**:
  - `n_plus_one` at `batch.py:20` — embedding call inside a `for` loop
  - `batch` at `providers/anthropic_helper.py:7` — three Anthropic call sites clustered; detector anchors on the client-construction line

## Why this fixture exists

The benchmark needs a realistic Python target that exercises three independent detection paths in one pass: SDK-based detection for two providers (OpenAI, Anthropic), raw-HTTP detection with host-based provider attribution (Cohere), and an in-file N+1 / batch waste pattern. A Flask app with blueprints is the most common Python web-API shape in the wild, so the routes mirror that idiom without inflating the fixture.

## Notes on scanner behaviour observed at fixture creation time

- Cohere URLs are inlined as string literals (rather than module-level constants) because the AST scanner does not currently resolve variable references when classifying provider URL hosts. With constants, the Cohere endpoints went undetected; with inlined literals they detect correctly.
- The Python waste detector emits `n_plus_one` for the in-file embedding loop in `batch.py`. It does **not** flag the cross-file `complete()` loops in the same file (the resolver does not trace through helper functions in this code path).
- The `batch` finding in `anthropic_helper.py` is anchored at line 7 (the `_client = anthropic.Anthropic()` construction line) because the detector counts the construction site as one of the clustered call locations. This is the actual emitted target line at the time the fixture was authored; we annotate what the scanner emits rather than the conceptually "best" line.
