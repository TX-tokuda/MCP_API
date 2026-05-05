import json
import requests

from core.config import OPENROUTER_API_KEY, OPENROUTER_MODEL
from tools.basic_tools import add, multiply


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "add",
            "description": "2つの整数を足し算する",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "integer"},
                    "b": {"type": "integer"},
                },
                "required": ["a", "b"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "multiply",
            "description": "2つの整数を掛け算する",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "integer"},
                    "b": {"type": "integer"},
                },
                "required": ["a", "b"],
            },
        },
    },
]


def call_tool(name: str, arguments: dict):
    if name == "add":
        return add(**arguments)
    if name == "multiply":
        return multiply(**arguments)

    raise ValueError(f"Unknown tool: {name}")


def generate_reply(message: str) -> str:
    if not OPENROUTER_API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "X-OpenRouter-Title": "fastapi-ai-study",
    }

    messages = [
        {
            "role": "system",
            "content": "計算が必要な場合は必ずtoolを使ってください。自分で計算してはいけません。",
        },
        {"role": "user", "content": message},
    ]

    payload = {
        "model": OPENROUTER_MODEL,
        "messages": messages,
        "tools": TOOLS,
        "tool_choice": "auto",
    }

    res = requests.post(url, headers=headers, json=payload, timeout=30)
    res.raise_for_status()

    data = res.json()
    msg = data["choices"][0]["message"]

    print(json.dumps(msg))

    tool_calls = msg.get("tool_calls")
    print("tool_calls:", tool_calls)

    # toolを使わなかった場合
    if not tool_calls:
        return msg.get("content") or "AIから有効な返答がありませんでした"

    # assistantのtool呼び出し発言を履歴に追加
    if msg.get("content") is None:
        msg["content"] = ""

    messages.append(msg)

    # toolを実行して結果をmessagesに追加
    for tool_call in tool_calls:
        function = tool_call["function"]
        tool_name = function["name"]
        arguments = json.loads(function["arguments"])

        result = call_tool(tool_name, arguments)

        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call["id"],
                "name": tool_name,
                "content": str(result),
            }
        )

    second_payload = {
        "model": OPENROUTER_MODEL,
        "messages": messages,
        "tools": TOOLS,
    }

    second_res = requests.post(url, headers=headers, json=second_payload, timeout=30)
    second_res.raise_for_status()

    second_data = second_res.json()
    return second_data["choices"][0]["message"]["content"]