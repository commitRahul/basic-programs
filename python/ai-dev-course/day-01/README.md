# Day 1 — What Is an LLM? + Your First AI Script

**Time:** ~3 hours  
**Goal:** Understand what LLMs are at a practical level, set up your environment, and explore **tokens** (the unit LLMs actually consume).

---

## Hour 1: Concepts

### 1.1 What is a Large Language Model (LLM)?

An LLM is a neural network trained on massive text to **predict the next token** (word piece).  
Stack billions of those predictions and you get something that *looks* like understanding.

```
Input:  "The capital of France is"
Model:  predicts → " Paris"
```

**Key insight:** It does not "look up facts" in a database. It predicts likely text based on patterns seen during training.

### 1.2 Tokens — the real currency

LLMs don't read words; they read **tokens** (subword chunks).

| Text | Approx. tokens |
|------|----------------|
| `"Hello"` | 1 |
| `"Hello, world!"` | 4 |
| `"ChatGPT"` | 2 |
| `"Python"` | 1 |
| `"supercalifragilisticexpialidocious"` | ~8 |

**Why tokens matter:**
- **Cost** — APIs charge per token (input + output)
- **Limits** — context window = max tokens in one request
- **Prompt design** — shorter prompts = cheaper + more room for answers

### 1.3 Context window

The **context window** is how much text the model can "see" at once (prompt + response combined).

Modern models: roughly 8K–200K+ tokens depending on model.

If your prompt + documents + answer exceed the window → truncation or errors.

### 1.4 Temperature (preview — we use this on Day 2)

| Temperature | Behavior |
|-------------|----------|
| `0.0` | Deterministic, same answer each time |
| `0.7` | Balanced creativity (common default) |
| `1.0+` | More random, creative, less predictable |

### 1.5 System vs user messages (preview — Day 2)

```
System:  "You are a helpful Python tutor. Be concise."
User:    "Explain list comprehensions."
```

The **system prompt** sets behavior; the **user message** is the actual request.

---

## Hour 1: Run the demo

From the course root:

```bash
cd python/ai-dev-course
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python day-01/01_token_explorer.py
```

Try editing the `SAMPLES` list in the script and re-run. Watch how token counts change.

---

## Hour 2: Your exercise

Open `day-01/exercises/exercise_01_tokens.py` and complete the three TODOs.

Run it:

```bash
python day-01/exercises/exercise_01_tokens.py
```

All tests should print `PASS`.

---

## Hour 3: Explain back (answer in your own words)

Reply to your instructor (me) with answers to these three questions:

1. **What is a token, and why do AI developers care about token count?**
2. **In one sentence, how does an LLM generate text?**
3. **What happens if your prompt + documents are larger than the context window?**

Optional stretch: Add 5 strings of your own to the token explorer and note which surprised you (longer/shorter than expected).

---

## Key terms (Day 1)

| Term | Meaning |
|------|---------|
| **LLM** | Large Language Model — predicts next tokens |
| **Token** | Subword unit the model reads/writes |
| **Context window** | Max tokens per request |
| **Inference** | Running the model to get a response (vs training) |
| **Prompt** | Text you send to the model |

---

## Tomorrow (Day 2)

Prompt engineering basics: system prompts, temperature, and your first **local** prompt playground (still no API key needed for most exercises).
