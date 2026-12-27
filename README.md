# Long Term Project Memory Agent: JSON Memory Bank in Python

A small Python experiment that gives an AI agent long term project memory: facts are taught from the command line, stored in a JSON memory bank, and injected into the prompt when a question is asked.

Full write-up: https://muhammadrauf.com/long-term-memory-ai-agent-python/

## Scope, read first

This is context injection, not retrieval. Every saved fact is sent on every question, with no search, ranking, timestamps, deduplication, contradiction handling, or forgetting. Malformed memory silently resets to empty on the next learn, valid JSON with the wrong shape crashes learning, and writes are direct with no lock, backup, or atomic rename. Treat the memory file as plain text that leaves your machine on every question.

## Features

- Teach one fact at a time with a learn command, stored in memory.json
- Ask questions answered from the saved memory context
- Seeded example facts about a project named Apollo
- Placeholder mock answer when the package or API key is missing

## Installation

```bash
git clone https://github.com/muhammadrauf786/Long-Term-Project-Memory-Agent.git
cd Long-Term-Project-Memory-Agent
pip install -r requirements.txt
python src/memory_agent.py --learn "We decided to migrate from AWS to GCP in Q3."
python src/memory_agent.py --ask "Which cloud provider are we migrating to?"
```

Set OPENAI_API_KEY in your environment for real answers. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists and passed in the 2026-12-27 check. Corruption probes on a scratch copy found silent reset after malformed JSON, AttributeError for object or string shaped memory, and empty or duplicate facts stored as taught. Live model answers were not verified.

## Limitations

- Whole memory injected every time: no search, selection, or token budget
- No dates, authors, sources, expiry, delete, or supersede: contradictions argue as equals
- Silent corruption recovery, shape crashes, unsafe concurrent writes
- Plain text memory sent to the model API on every question, no redaction
- Unpinned openai dependency, hardcoded older model, mixed old and new client setup
- Fixed memory path beside the source tree, no per-project file option

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Shape validation, atomic writes, provenance, and selection before injection are the highest value first fixes.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
