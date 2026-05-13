"""
Basic chat completions example.

Vendored from openai/openai-cookbook examples/How_to_format_inputs_to_ChatGPT_models.ipynb.
Code cells extracted from notebook; markdown stripped.
"""

from openai import OpenAI
import os
import json

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY", "<your OpenAI API key if not set as env var>"))


MODEL = "gpt-3.5-turbo"


def simple_completion():
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Knock knock."},
            {"role": "assistant", "content": "Who's there?"},
            {"role": "user", "content": "Orange."},
        ],
        temperature=0,
    )
    print(json.dumps(json.loads(response.model_dump_json()), indent=4))
    return response.choices[0].message.content


def pirate_explainer():
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Explain asynchronous programming in the style of the pirate Blackbeard."},
        ],
        temperature=0,
    )
    return response.choices[0].message.content


def few_shot_translation():
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful, pattern-following assistant."},
            {"role": "user", "content": "Help me translate the following corporate jargon into plain English."},
            {"role": "assistant", "content": "Sure, I'd be happy to!"},
            {"role": "user", "content": "New synergies will help drive top-line growth."},
            {"role": "assistant", "content": "Things working well together will increase revenue."},
            {"role": "user", "content": "This late pivot means we don't have time to boil the ocean for the client deliverable."},
        ],
        temperature=0,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    print(simple_completion())
    print(pirate_explainer())
    print(few_shot_translation())
