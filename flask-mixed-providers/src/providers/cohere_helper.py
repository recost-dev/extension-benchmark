"""Cohere helper using raw `requests.post()` (no SDK).

Exists to exercise the raw-HTTP detection path (A2) and provider
attribution from the URL host (`api.cohere.ai`).
"""
import os

import requests


def classify_raw(inputs: list[str]) -> list[dict]:
    response = requests.post(
        "https://api.cohere.ai/v1/classify",
        headers={
            "Authorization": f"Bearer {os.environ['COHERE_API_KEY']}",
            "Content-Type": "application/json",
        },
        json={
            "model": "embed-english-v3.0",
            "inputs": inputs,
            "examples": [],
        },
        timeout=30,
    )
    response.raise_for_status()
    return response.json()["classifications"]


def embed_raw(text: str) -> list[float]:
    response = requests.post(
        "https://api.cohere.ai/v1/embed",
        headers={
            "Authorization": f"Bearer {os.environ['COHERE_API_KEY']}",
            "Content-Type": "application/json",
        },
        json={
            "model": "embed-english-v3.0",
            "texts": [text],
            "input_type": "search_document",
        },
        timeout=30,
    )
    response.raise_for_status()
    return response.json()["embeddings"][0]
