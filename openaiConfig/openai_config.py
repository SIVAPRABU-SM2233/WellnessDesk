from openai import OpenAI

from tools.tool_definitions import TOOLS

client = OpenAI()


def get_completion(prompt, model = "gpt-4o-mini", tools = None, tool_choice = None):
    response = client.chat.completions.create(
        model=model,
        messages=prompt,
        tools=tools,
        tool_choice=tool_choice
    )

    return response
