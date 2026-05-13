"""API key loader. Reads provider keys from env vars."""
import os


class MissingKeyError(RuntimeError):
    pass


def require_env(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise MissingKeyError(f"Missing required env var: {name}")
    return value


def has_openai_key() -> bool:
    return bool(os.environ.get("OPENAI_API_KEY"))


def has_anthropic_key() -> bool:
    return bool(os.environ.get("ANTHROPIC_API_KEY"))


def has_cohere_key() -> bool:
    return bool(os.environ.get("COHERE_API_KEY"))
