"""Per-item summarization loop — intentionally an N+1 / batch pattern.

`embed_each` calls the OpenAI SDK directly inside a `for` loop so the
Python waste detector can flag the in-file batch opportunity.

`summarize_all` goes through the `complete()` helper to exercise the
cross-file path (it may or may not be flagged depending on resolver
coverage).
"""
from openai import OpenAI

from providers.openai_helper import complete

_client = OpenAI()


def embed_each(items: list[str]) -> list[list[float]]:
    out: list[list[float]] = []
    for item in items:
        res = _client.embeddings.create(
            model="text-embedding-3-small",
            input=item,
        )
        out.append(res.data[0].embedding)
    return out


def summarize_all(items: list[str]) -> list[str]:
    out: list[str] = []
    for item in items:
        result = complete(f"Summarize: {item}")
        out.append(result)
    return out


def summarize_all_with_prefix(items: list[str], prefix: str) -> list[str]:
    out: list[str] = []
    for item in items:
        out.append(complete(f"{prefix}: {item}"))
    return out
