"""Anthropic Python SDK helper.

Wraps `client.messages.create` for the summarize route.
"""
import anthropic

_client = anthropic.Anthropic()


def summarize(text: str) -> str:
    msg = _client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=512,
        messages=[{"role": "user", "content": f"Summarize: {text}"}],
    )
    return msg.content[0].text


def summarize_with_style(text: str, style: str) -> str:
    msg = _client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=512,
        system=f"Summarize in a {style} style.",
        messages=[{"role": "user", "content": text}],
    )
    return msg.content[0].text
