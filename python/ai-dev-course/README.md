# 90-Day AI Developer Course

A hands-on path from software developer to LLM-focused AI engineer.

## Structure

```
ai-dev-course/
├── README.md           # This file
├── requirements.txt    # Shared dependencies
├── .env.example        # API keys template (Day 3+)
├── day-01/             # Week 1, Day 1
├── day-02/             # Week 1, Day 2 (coming)
└── ...
```

## Setup (once)

```bash
cd python/ai-dev-course
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**Linux note:** If `venv` fails, install it first: `sudo apt install python3-venv`  
**Alternative:** `pip install -r requirements.txt` in your user environment also works for Day 1.

## Daily rhythm (~3 hours)

1. **Hour 1** — Read the lesson, run demo scripts, ask questions
2. **Hour 2** — Complete the exercise(s)
3. **Hour 3** — "Explain back" check + stretch goal (optional)

## Progress

| Day | Topic | Status |
|-----|-------|--------|
| 1 | LLM basics + tokens | Done |
| 2 | Prompts + parameters | In progress |
| 3 | First API call | — |
