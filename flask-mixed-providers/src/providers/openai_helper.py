"""OpenAI Python SDK helper.

Wraps `client.chat.completions.create` so the rest of the app can call a
plain `complete()` function and stay decoupled from the SDK shape.
"""
from openai import OpenAI

_client = OpenAI()


def complete(prompt: str) -> str:
    response = _client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content or ""


def complete_with_system(system_prompt: str, user_prompt: str) -> str:
    response = _client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content or ""
