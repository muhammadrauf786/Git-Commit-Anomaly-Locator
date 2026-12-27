# Contributing

Thanks for your interest in Git Commit Anomaly Locator.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for input format, verdict format, or Git integration changes.
- A missing package or key must be a clear setup error, never a named culprit.
- Add tests for empty, wrong shaped, and oversized logs, plus invented hash replies.
- Never commit real API keys, private diffs, or secrets in fixtures. Use synthetic commits.
