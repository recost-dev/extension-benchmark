"""
Function calling with chat completions.

Vendored from openai/openai-cookbook examples/How_to_call_functions_with_chat_models.ipynb.
Code cells extracted from notebook; markdown stripped.
"""

import json
from openai import OpenAI
from tenacity import retry, wait_random_exponential, stop_after_attempt

GPT_MODEL = "gpt-5"
client = OpenAI()


@retry(wait=wait_random_exponential(multiplier=1, max=40), stop=stop_after_attempt(3))
def chat_completion_request(messages, tools=None, tool_choice=None, model=GPT_MODEL):
    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=tools,
            tool_choice=tool_choice,
        )
        return response
    except Exception as e:
        print("Unable to generate ChatCompletion response")
        print(f"Exception: {e}")
        return e


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_current_weather",
            "description": "Get the current weather",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city and state, e.g. San Francisco, CA",
                    },
                    "format": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"],
                        "description": "The temperature unit to use. Infer this unit from the forecast location.",
                    },
                },
                "required": ["location", "format"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_n_day_weather_forecast",
            "description": "Get an N-day weather forecast",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city and state, e.g. San Francisco, CA",
                    },
                    "format": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"],
                        "description": "The temperature unit to use. Infer this unit from the forecast location.",
                    },
                    "num_days": {
                        "type": "integer",
                        "description": "The number of days to forecast",
                    },
                },
                "required": ["location", "format", "num_days"],
            },
        },
    },
]


def forced_tool_call():
    messages = []
    messages.append(
        {
            "role": "system",
            "content": "Don't make assumptions about what values to plug into functions. Ask for clarification if a user request is ambiguous.",
        }
    )
    messages.append({"role": "user", "content": "Give me a weather report for Toronto, Canada."})
    chat_response = chat_completion_request(
        messages,
        tools=tools,
        tool_choice={"type": "function", "function": {"name": "get_n_day_weather_forecast"}},
    )
    return chat_response


def parallel_tool_call():
    messages = []
    messages.append(
        {
            "role": "system",
            "content": "Don't make assumptions about what values to plug into functions. Ask for clarification if a user request is ambiguous.",
        }
    )
    messages.append(
        {
            "role": "user",
            "content": "what is the weather going to be like in San Francisco and Glasgow over the next 4 days",
        }
    )
    chat_response = chat_completion_request(messages, tools=tools, model="gpt-4o")
    return chat_response.choices[0].message.tool_calls


def loop_back_function_result(conn, db_tools):
    messages = [{"role": "user", "content": "What is the name of the album with the most tracks?"}]
    response = client.chat.completions.create(
        model=GPT_MODEL,
        messages=messages,
        tools=db_tools,
        tool_choice="auto",
    )
    response_message = response.choices[0].message
    messages.append(response_message.to_dict())

    tool_calls = response_message.tool_calls
    if tool_calls:
        tool_call_id = tool_calls[0].id
        tool_function_name = tool_calls[0].function.name
        tool_query_string = json.loads(tool_calls[0].function.arguments)["query"]

        if tool_function_name == "ask_database":
            results = str(conn.execute(tool_query_string).fetchall())
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call_id,
                    "name": tool_function_name,
                    "content": results,
                }
            )
            model_response_with_function_call = client.chat.completions.create(
                model=GPT_MODEL,
                messages=messages,
            )
            return model_response_with_function_call.choices[0].message.content
    return response_message.content


if __name__ == "__main__":
    print(forced_tool_call())
    print(parallel_tool_call())
