# Contributing

Thanks for your interest in Long Term Project Memory Agent.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for schema, retrieval, or forgetting changes.
- Corruption must warn and preserve the damaged file, never silently reset.
- Add tests for malformed, wrong shape, duplicate, and concurrent write cases.
- Never commit real API keys or private project memory.
