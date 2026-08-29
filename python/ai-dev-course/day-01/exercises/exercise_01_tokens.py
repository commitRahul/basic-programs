#!/usr/bin/env python3
"""
Day 1 Exercise: Token Basics

Complete the three functions below, then run:
  python day-01/exercises/exercise_01_tokens.py

Goal: prove you understand tokens by implementing simple helpers.
"""

import tiktoken

ENCODING = tiktoken.get_encoding("cl100k_base")


def count_tokens(text: str) -> int:
    """Return the number of tokens in text."""
    # TODO 1: use ENCODING.encode(text) and return the length
    return len(ENCODING.encode(text))


def fits_in_context(text: str, max_tokens: int) -> bool:
    """Return True if text uses at most max_tokens."""
    # TODO 2: use count_tokens
    return count_tokens(text) <= max_tokens


def truncate_to_tokens(text: str, max_tokens: int) -> str:
    """
    Return text truncated to at most max_tokens.
    Hint: encode → slice [:max_tokens] → decode
    """
    # TODO 3: truncate without breaking mid-token (encode/decode handles this)
    return ENCODING.decode(ENCODING.encode(text)[:max_tokens])
    # raise NotImplementedError("TODO 3: implement truncate_to_tokens")


# --- Tests (do not edit below) ---

def run_tests() -> None:
    tests_passed = 0
    tests_total = 0

    def check(name: str, condition: bool) -> None:
        nonlocal tests_passed, tests_total
        tests_total += 1
        status = "PASS" if condition else "FAIL"
        print(f"  [{status}] {name}")
        if condition:
            tests_passed += 1

    print("Running tests...\n")

    # Test count_tokens
    check("count_tokens: empty", count_tokens("") == 0)
    check("count_tokens: hello", count_tokens("hello") == 1)
    check("count_tokens: hello world", count_tokens("hello world") == 2)

    # Test fits_in_context
    check("fits: short text", fits_in_context("hi", 10) is True)
    check("fits: exact limit", fits_in_context("hello world", 2) is True)
    check("fits: over limit", fits_in_context("hello world", 1) is False)

    # Test truncate_to_tokens
    check("truncate: under limit", truncate_to_tokens("hello", 10) == "hello")
    check("truncate: exact", truncate_to_tokens("hello world", 2) == "hello world")
    truncated = truncate_to_tokens("hello world foo", 2)
    check("truncate: cuts", truncated == "hello world")
    check("truncate: empty", truncate_to_tokens("anything", 0) == "")

    print(f"\n{tests_passed}/{tests_total} tests passed.")
    if tests_passed == tests_total:
        print("\nDay 1 exercise complete! Answer the explain-back questions in day-01/README.md")
    else:
        print("\nKeep going — fix failing tests before moving to Day 2.")


if __name__ == "__main__":
    run_tests()
