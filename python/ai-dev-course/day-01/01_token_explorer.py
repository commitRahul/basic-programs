#!/usr/bin/env python3
"""
Day 1 Demo: Token Explorer

Shows how text is split into tokens — the fundamental unit of LLM cost and limits.

Run: python day-01/01_token_explorer.py
"""

import tiktoken

# cl100k_base is used by GPT-4, GPT-3.5-turbo, and many modern models
ENCODING = tiktoken.get_encoding("cl100k_base")

SAMPLES = [
    "Hello, world!",
    "The quick brown fox jumps over the lazy dog.",
    "ChatGPT",
    "AI",
    "def hello(): print('hi')",
    "🚀 emoji costs extra tokens sometimes",
    "Bonjour le monde",  # French
    "こんにちは",           # Japanese
]


def count_tokens(text: str) -> int:
    return len(ENCODING.encode(text))


def show_tokens(text: str) -> None:
    tokens = ENCODING.encode(text)
    decoded = [ENCODING.decode([t]) for t in tokens]
    return tokens, decoded


def main() -> None:
    print("=" * 60)
    print("DAY 1: TOKEN EXPLORER")
    print("=" * 60)
    print()
    print("Model encoding: cl100k_base (GPT-4 / GPT-3.5 family)")
    print()

    for text in SAMPLES:
        tokens, pieces = show_tokens(text)
        print(f"Text:   {text!r}")
        print(f"Tokens: {len(tokens)}")
        print(f"Pieces: {pieces}")
        print("-" * 40)

    # Cost preview (rough GPT-4o-mini pricing as of 2024–2025)
    sample = "Explain recursion in Python in two sentences."
    n = count_tokens(sample)
    cost_per_1m_input = 0.15  # USD per 1M input tokens (example rate)
    cost = (n / 1_000_000) * cost_per_1m_input
    print()
    print("COST PREVIEW (example rates, check current pricing):")
    print(f"  Prompt: {sample!r}")
    print(f"  Tokens: {n}")
    print(f"  Est. input cost: ${cost:.8f} per request")


if __name__ == "__main__":
    main()
