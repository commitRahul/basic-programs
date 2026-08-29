#!/usr/bin/env python3
"""
Day 2 Exercise: Prompt Builder

Complete the functions below, then run:
  python day-02/exercises/exercise_02_prompts.py
"""

from __future__ import annotations

import tiktoken

ENCODING = tiktoken.get_encoding("cl100k_base")
TOKENS_PER_MESSAGE = 4


def build_messages(
    system: str,
    user: str,
    history: list[dict[str, str]] | None = None,
) -> list[dict[str, str]]:
    """
    Build a standard messages list.

    Structure: [system] + optional history + [user]
    History items must already have role + content keys.
    """
    # TODO 1
    raise NotImplementedError("TODO 1: implement build_messages")


def add_few_shot_examples(
    messages: list[dict[str, str]],
    examples: list[tuple[str, str]],
) -> list[dict[str, str]]:
    """
    Insert few-shot examples before the final user message.

    `examples` = list of (user_content, assistant_content) pairs.
    The last message in `messages` must be a user message (the real task).

    Returns a NEW list (do not mutate the input).
    """
    # TODO 2
    raise NotImplementedError("TODO 2: implement add_few_shot_examples")


def estimate_messages_tokens(messages: list[dict[str, str]]) -> int:
    """Estimate token count for a messages list."""
    # TODO 3 — same logic as Day 2 demo
    raise NotImplementedError("TODO 3: implement estimate_messages_tokens")


def pick_temperature(task: str) -> float:
    """
    Return recommended temperature for the task type.

    Tasks: "json", "code", "creative", "chat"
    """
    # TODO 4
    raise NotImplementedError("TODO 4: implement pick_temperature")


# --- Tests (do not edit below) ---

def run_tests() -> None:
    passed = 0
    total = 0

    def check(name: str, ok: bool) -> None:
        nonlocal passed, total
        total += 1
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
        if ok:
            passed += 1

    print("Running tests...\n")

    # build_messages
    msgs = build_messages("You are helpful.", "Hello!")
    check("build: has system", msgs[0] == {"role": "system", "content": "You are helpful."})
    check("build: ends with user", msgs[-1] == {"role": "user", "content": "Hello!"})
    check("build: length", len(msgs) == 2)

    history = [{"role": "user", "content": "Hi"}, {"role": "assistant", "content": "Hey!"}]
    msgs2 = build_messages("Sys", "Question?", history=history)
    check("build: with history length", len(msgs2) == 4)
    check("build: history preserved", msgs2[1:3] == history)

    # add_few_shot_examples
    base = build_messages("Classify sentiment.", "Text: great!")
    examples = [("Text: bad", "negative"), ("Text: ok", "neutral")]
    few = add_few_shot_examples(base, examples)
    check("few-shot: longer", len(few) == len(base) + 4)
    check("few-shot: example user", few[1] == {"role": "user", "content": "Text: bad"})
    check("few-shot: example assistant", few[2] == {"role": "assistant", "content": "negative"})
    check("few-shot: real question last", few[-1] == {"role": "user", "content": "Text: great!"})
    check("few-shot: no mutation", len(base) == 2)

    # estimate_messages_tokens
    est = estimate_messages_tokens([{"role": "user", "content": "hello world"}])
    check("tokens: reasonable", 10 <= est <= 20)

    # pick_temperature
    check("temp: json", pick_temperature("json") == 0.0)
    check("temp: code", 0.0 <= pick_temperature("code") <= 0.3)
    check("temp: creative", pick_temperature("creative") >= 0.8)
    check("temp: chat", 0.4 <= pick_temperature("chat") <= 0.8)

    print(f"\n{passed}/{total} tests passed.")
    if passed == total:
        print("\nDay 2 exercise complete! Answer the explain-back questions in day-02/README.md")
    else:
        print("\nFix failing tests before Day 3.")


if __name__ == "__main__":
    run_tests()
