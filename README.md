# Autonomous Bug Bisect Agent (Git Commit Anomaly Locator)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This tool acts as an AI-powered `git bisect`. Instead of running tests manually on every commit, you provide a description of the bug and a JSON file representing a series of git commits (with their diffs). The agent analyzes the code changes and identifies exactly which commit likely introduced the bug.

## Features
- **Diff Analysis:** Reads and understands code modifications across multiple commits.
- **Root Cause Reasoning:** Not only identifies the culprit commit but explains *why* the diff caused the issue.
- **Automated Triage:** Speeds up the debugging process in large codebases.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the bisect agent by providing the commit log and a description of the bug:
```bash
python src/bug_bisect_agent.py --log mock_git_log.json --bug "The login endpoint is returning a 500 error because of a missing database connection object."
```
