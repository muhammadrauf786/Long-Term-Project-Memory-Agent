# Memory-Augmented QA Agent (Long Term Project Memory Agent)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This agent demonstrates how to give an LLM long-term persistent memory. It uses a local JSON file (`memory.json`) to store facts, decisions, and context about a project. When queried, it injects its memory into its context window, providing highly accurate, contextual answers. It can also "learn" new facts on the fly.

## Features
- **Persistent Storage:** Reads and writes context to a local JSON file.
- **Learn Mode:** Add new facts to the agent's memory bank via CLI.
- **Contextual QA:** Ask questions, and the agent synthesizes answers based on its accumulated knowledge.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
**To teach the agent a new fact:**
```bash
python src/memory_agent.py --learn "We decided to migrate from AWS to GCP in Q3."
```

**To ask a question based on its memory:**
```bash
python src/memory_agent.py --ask "Which cloud provider are we migrating to?"
```
