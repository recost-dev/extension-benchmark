"""
Streaming chat completions.

Vendored from openai/openai-cookbook examples/How_to_stream_completions.ipynb.
Code cells extracted from notebook; markdown stripped.
"""

import time
from openai import OpenAI
import os

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY", "<your OpenAI API key if not set as env var>"))


def non_streaming_count_to_100():
    start_time = time.time()
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": "Count to 100, with a comma between each number and no newlines. E.g., 1, 2, 3, ...",
            }
        ],
        temperature=0,
    )
    response_time = time.time() - start_time
    print(f"Full response received {response_time:.2f} seconds after request")
    print(f"Full response received:\n{response}")
    return response


def basic_stream():
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": "What's 1+1? Answer in one word."}
        ],
        temperature=0,
        stream=True,
    )

    for chunk in response:
        print(chunk)
        print(chunk.choices[0].delta.content)
        print("****************")


def streaming_count_to_100():
    start_time = time.time()
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": "Count to 100, with a comma between each number and no newlines. E.g., 1, 2, 3, ...",
            }
        ],
        temperature=0,
        stream=True,
    )

    collected_chunks = []
    collected_messages = []
    for chunk in response:
        chunk_time = time.time() - start_time
        collected_chunks.append(chunk)
        chunk_message = chunk.choices[0].delta.content
        collected_messages.append(chunk_message)
        print(f"Message received {chunk_time:.2f} seconds after request: {chunk_message}")

    print(f"Full response received {chunk_time:.2f} seconds after request")
    collected_messages = [m for m in collected_messages if m is not None]
    full_reply_content = "".join(collected_messages)
    print(f"Full conversation received: {full_reply_content}")


def streaming_with_usage():
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": "What's 1+1? Answer in one word."}
        ],
        temperature=0,
        stream=True,
        stream_options={"include_usage": True},
    )

    for chunk in response:
        print(f"choices: {chunk.choices}\nusage: {chunk.usage}")
        print("****************")


if __name__ == "__main__":
    non_streaming_count_to_100()
    basic_stream()
    streaming_count_to_100()
    streaming_with_usage()
