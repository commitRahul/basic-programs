#!/usr/bin/env python3
"""
Day 2 Demo: Prompt Playground

Builds structured chat prompts for different scenarios and estimates token cost.

Run: python day-02/02_prompt_playground.py
"""

from __future__ import annotations

import json
import tiktoken

ENCODING = tiktoken.get_encoding("cl100k_base")

# Rough per-message overhead when counting tokens (role markers, etc.)
TOKENS_PER_MESSAGE = 4


def estimate_messages_tokens(messages: list[dict[str, str]]) -> int:
    """Estimate total tokens for a messages list (OpenAI-style)."""
    total = 0
    for msg in messages:
        total += TOKENS_PER_MESSAGE
        total += len(ENCODING.encode(msg.get("content", "")))
    return total + 2  # reply priming


def build_code_reviewer_prompt(code: str) -> list[dict[str, str]]:
    """Structured prompt for code review."""
    return [
        {
            "role": "system",
            "content": (
                "You are a senior Python code reviewer. "
                "Find bugs, style issues, and suggest improvements. "
                "Reply in bullet points. Max 5 bullets. Be constructive."
            ),
        },
        {
            "role": "user",
            "content": f"Review this code:\n\n```python\n{code}\n```",
        },
    ]


def build_few_shot_classifier_prompt(text: str) -> list[dict[str, str]]:
    """Few-shot sentiment classifier."""
    return [
        {
            "role": "system",
            "content": "Classify sentiment as positive, negative, or neutral. Reply with one word only.",
        },
        {"role": "user", "content": 'Text: "I love this product!"'},
        {"role": "assistant", "content": "positive"},
        {"role": "user", "content": 'Text: "Terrible experience, never again."'},
        {"role": "assistant", "content": "negative"},
        {"role": "user", "content": 'Text: "It arrived on time."'},
        {"role": "assistant", "content": "neutral"},
        {"role": "user", "content": f'Text: "{text}"'},
    ]


def build_json_extractor_prompt(document: str) -> list[dict[str, str]]:
    """Prompt that requests structured JSON output."""
    return [
        {
            "role": "system",
            "content": (
                "Extract contact info from documents. "
                "Reply ONLY with valid JSON: "
                '{"name": "...", "email": "...", "phone": "..."}. '
                "Use null for missing fields."
            ),
        },
        {"role": "user", "content": document},
    ]


SCENARIOS = [
    ("Code review", build_code_reviewer_prompt("def add(a,b):\n  return a+b")),
    ("Few-shot sentiment", build_few_shot_classifier_prompt("Best day ever!")),
    (
        "JSON extraction",
        build_json_extractor_prompt(
            "Contact Jane Doe at jane@example.com or call 555-1234."
        ),
    ),
]


def main() -> None:
    print("=" * 60)
    print("DAY 2: PROMPT PLAYGROUND")
    print("=" * 60)

    for name, messages in SCENARIOS:
        tokens = estimate_messages_tokens(messages)
        print(f"\n--- {name} ({tokens} est. tokens) ---")
        print(json.dumps(messages, indent=2))

    print("\n" + "=" * 60)
    print("PARAMETER GUIDE (use on Day 3 with real API):")
    print("  Code review      → temperature=0.2, max_tokens=500")
    print("  Sentiment        → temperature=0.0, max_tokens=10")
    print("  JSON extraction  → temperature=0.0, max_tokens=200")
    print("=" * 60)


if __name__ == "__main__":
    main()
