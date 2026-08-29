#!/usr/bin/env python3
"""
Day 1 Solution (for self-check after you try the exercise)

Only open this AFTER attempting exercise_01_tokens.py yourself.
"""

import tiktoken

ENCODING = tiktoken.get_encoding("cl100k_base")


def count_tokens(text: str) -> int:
    return len(ENCODING.encode(text))


def fits_in_context(text: str, max_tokens: int) -> bool:
    return count_tokens(text) <= max_tokens


def truncate_to_tokens(text: str, max_tokens: int) -> str:
    token_ids = ENCODING.encode(text)
    return ENCODING.decode(token_ids[:max_tokens])
