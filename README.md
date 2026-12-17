# Pawzio Support Agent

AI customer-support agent for PawzioShop and e-commerce stores, built with Python automation.

## Overview

Pawzio Support Agent is a starter project for automating common e-commerce customer-support questions. It is being developed in the context of [PawzioShop](https://www.pawzioshop.com), my own live online store, with the goal of helping shoppers get fast answers about shipping, returns, payments, and order tracking — and handing off to a human when the agent is not confident.

## Current status

Early starter implementation. `main.py` currently provides a simple, dependency-free, keyword-based support agent that runs in the terminal. It is the foundation for a future AI-powered version connected to real store data.

## What it does today

- Answers common questions about shipping, returns/exchanges, payments, and order tracking
- Falls back to a human-support message when no topic matches
- Runs with plain Python — no external dependencies

## How to run

```bash
python main.py
```

Then type a question, for example:

```text
How long does shipping take?
Can I return a product?
How do I track my order?
```

Type `exit` to quit.

## Project structure

```text
.
├── main.py    # Keyword-based support agent (starter implementation)
└── README.md
```

## Roadmap

- [ ] Connect to real PawzioShop product, shipping, and policy data
- [ ] Add an LLM-powered answer layer with guardrails and human handoff
- [ ] Support Portuguese and English conversations
- [ ] Embeddable website/store chat widget
- [ ] Conversation logging and unanswered-question reports

## Author

Built by [Nicolas Araújo](https://github.com/devniczin) — AI Website Builder & Automation Specialist.

- Website: [pawzioshop.com](https://www.pawzioshop.com)
- Email: [araujosfcontato@gmail.com](mailto:araujosfcontato@gmail.com)
- LinkedIn: [linkedin.com/in/nicolasaraujocc](https://www.linkedin.com/in/nicolasaraujocc/)


## Input / Process / Output

- **Input:** A customer question.
- **Process:** Keyword matching for topics such as shipping, returns, and contact.
- **Output:** A policy answer, or a handoff to human support when no topic matches.

## Limitations

- Rule-based and English only.
- No order lookup — it cannot check a specific order's status.
