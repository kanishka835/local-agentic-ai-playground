# Local Agentic AI Playground

A from-scratch project to deepen my understanding of agentic AI patterns,
built locally using free, open-source tools. No Azure, no API keys —
everything runs on my laptop.

This project follows my participation in the **Microsoft Agentic AI Hackathon**
and is intended to reinforce the concepts I learned there by re-building the
core patterns from first principles.

## What this project demonstrates

- Calling a locally-running LLM (Ollama + Llama 3.2)
- Retrieval-Augmented Generation (RAG) over user-supplied documents
- Tool-calling agents that decide when to use a tool vs. answer directly
- Conversational memory across turns
- Multi-agent orchestration with collaborating specialized agents

## Tech stack

- **Python 3.14** — the language
- **Ollama** — runs the LLM locally (free, private)
- **LangChain** — agent framework (vendor-neutral counterpart to Microsoft Agent Framework)
- **Llama 3.2 (3B)** — small open-source LLM running on the laptop

## Progression

| Stage | Focus | Status |
|-------|-------|--------|
| 1 | First local LLM call via LangChain + Ollama | Complete |
| 2 | Document Q&A with RAG | Complete |
| 3 | Tool-calling agent | Coming |
| 4 | Memory + multi-agent | Coming |

## Running locally

Prerequisites: Python 3.10+, Ollama installed (https://ollama.com).

1. Pull the model: `ollama pull llama3.2:3b`
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `.\venv\Scripts\Activate.ps1` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Run Stage 1: `python stage1_hello.py`
6. Place any PDF you want to query in the project root as `document.pdf`
7. Build the index: `python stage2_index.py`
8. Ask questions: `python stage2_ask.py`

## Why I built this

After completing four Azure-based agentic AI projects in a hackathon, I wanted
to strip the patterns down to their essentials — no managed services, no cloud —
and re-build them myself. Understanding what the platform does for you starts
with doing it yourself once.
