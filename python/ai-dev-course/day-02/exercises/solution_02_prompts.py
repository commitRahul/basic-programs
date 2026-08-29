"""Day 2 solution — open only after attempting the exercise."""

from __future__ import annotations

import tiktoken

ENCODING = tiktoken.get_encoding("cl100k_base")
TOKENS_PER_MESSAGE = 4


def build_messages(
    system: str,
    user: str,
    history: list[dict[str, str]] | None = None,
) -> list[dict[str, str]]:
    messages: list[dict[str, str]] = [{"role": "system", "content": system}]
    if history:
        messages.extend(history)
    messages.append({"role": "user", "content": user})
    return messages


def add_few_shot_examples(
    messages: list[dict[str, str]],
    examples: list[tuple[str, str]],
) -> list[dict[str, str]]:
    if not messages or messages[-1]["role"] != "user":
        raise ValueError("Last message must be a user message")

    head = messages[:-1]
    tail_user = messages[-1]
    few_shot: list[dict[str, str]] = []
    for user_content, assistant_content in examples:
        few_shot.append({"role": "user", "content": user_content})
        few_shot.append({"role": "assistant", "content": assistant_content})
    return head + few_shot + [tail_user]


def estimate_messages_tokens(messages: list[dict[str, str]]) -> int:
    total = 0
    for msg in messages:
        total += TOKENS_PER_MESSAGE
        total += len(ENCODING.encode(msg.get("content", "")))
    return total + 2


def pick_temperature(task: str) -> float:
    mapping = {
        "json": 0.0,
        "code": 0.2,
        "creative": 1.0,
        "chat": 0.7,
    }
    return mapping[task]
