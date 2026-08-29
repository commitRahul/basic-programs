# Day 2 — Prompts: Roles, Few-Shot, and Parameters

**Time:** ~3 hours  
**Goal:** Learn how to *structure* prompts like a professional AI developer — before we call any API.

Still **no API key** required today.

---

## Hour 1: Concepts

### 2.1 Chat messages have roles

Modern LLM APIs use a **list of messages**, not one big string:

```python
messages = [
    {"role": "system",    "content": "You are a concise Python tutor."},
    {"role": "user",      "content": "What is a list comprehension?"},
    {"role": "assistant", "content": "A list comprehension is ..."},  # optional history
    {"role": "user",      "content": "Show me an example."},
]
```

| Role | Purpose |
|------|---------|
| **system** | Sets behavior, tone, constraints (invisible to end user in apps) |
| **user** | The human's request |
| **assistant** | Model's previous replies (conversation history) |

**Rule of thumb:** Put rules in `system`, put the task in `user`.

### 2.2 Few-shot prompting

Show the model **examples** of input → output before asking your real question:

```
User: Translate to French: "Good morning"
Assistant: "Bonjour"

User: Translate to French: "Thank you"
Assistant: "Merci"

User: Translate to French: "See you later"
Assistant: ???
```

The model learns the *pattern* from examples. This often beats long instructions.

### 2.3 Temperature & top_p (parameters)

These control **randomness** at inference time:

| Parameter | Range | Effect |
|-----------|-------|--------|
| **temperature** | 0.0 – 2.0 | Low = deterministic; high = creative/random |
| **top_p** | 0.0 – 1.0 | Nucleus sampling — limit to top probability mass |

**When to use what:**

| Task | temperature |
|------|-------------|
| Code generation, data extraction, JSON | `0.0 – 0.3` |
| General Q&A | `0.5 – 0.7` |
| Creative writing, brainstorming | `0.8 – 1.2` |

You can't feel temperature without an API — we'll test it live on **Day 3**.

### 2.4 Good system prompt checklist

1. **Role** — "You are a ..."
2. **Constraints** — length, format, what NOT to do
3. **Output format** — "Reply in JSON", "Use bullet points"
4. **Tone** — formal, casual, teaching

Bad: `"Be helpful."`  
Good: `"You are a Python tutor. Explain in ≤3 sentences. Use code examples. Never write full solutions — guide the student."`

### 2.5 Token budget for prompts

Every message costs tokens. Before sending to an API, **estimate** prompt size:

```
system + few-shot examples + user question + expected answer ≤ context window
```

You'll implement this in today's exercise.

---

## Hour 1: Run the demo

```bash
cd python/ai-dev-course
source .venv/bin/activate
python day-02/02_prompt_playground.py
```

Edit the scenarios at the bottom of the file and re-run. Notice how message structure changes per use case.

---

## Hour 2: Your exercise

Open `day-02/exercises/exercise_02_prompts.py` and complete the TODOs.

```bash
python day-02/exercises/exercise_02_prompts.py
```

Goal: **12/12 tests PASS**.

---

## Hour 3: Explain back

Reply with answers in your own words:

1. **What's the difference between a system message and a user message?**
2. **When would you use few-shot prompting instead of a long instruction?**
3. **You need JSON output from an LLM — what temperature would you pick and why?**

Optional stretch: Write a system prompt for an AI that reviews your code (role + constraints + output format).

---

## Key terms (Day 2)

| Term | Meaning |
|------|---------|
| **System prompt** | Instructions that shape model behavior |
| **Few-shot** | Examples in the prompt before the real task |
| **Zero-shot** | No examples — just instructions |
| **Temperature** | Randomness knob (0 = predictable) |
| **Inference parameters** | Settings like temperature, max_tokens, top_p |

---

## Tomorrow (Day 3)

Your **first real API call** — we'll chat with GPT/Claude. You'll need an API key by then.

Get one from [OpenAI](https://platform.openai.com/api-keys) or [Anthropic](https://console.anthropic.com/). ~$5 credit is enough for weeks of learning.
