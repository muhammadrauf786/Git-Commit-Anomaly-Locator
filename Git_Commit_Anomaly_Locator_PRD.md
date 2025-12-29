# Product Requirements Document (PRD)

**Project Title:** Autonomous Bug Bisect Agent (Git Commit Anomaly Locator)
**Category:** Python - AI Agents & Orchestration
**Target Audience:** DevOps, QA Engineers, Developers.

## 1. Executive Summary & Objective
Finding exactly which commit introduced a bug is tedious. The Autonomous Bug Bisect Agent automates this by reading a sequence of simulated git commit messages and code diffs, utilizing an LLM to identify the exact commit that likely introduced a described anomaly/bug.

## 2. Core Features & Capabilities
- **Simulated Git Log Parsing:** Reads a JSON file simulating a `git log -p` output (commit hash, message, and diff).
- **Anomaly Detection:** Compares the user's description of a bug against the diffs to find the culprit.
- **Agentic Reasoning:** Explains *why* it believes a specific commit caused the issue based on code context.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `json`

### 3.1 Required Directory Structure
```text
Git_Commit_Anomaly_Locator/
├── Git_Commit_Anomaly_Locator_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── bug_bisect_agent.py
└── tests/
    └── test_bug_bisect_agent.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Developer Productivity & QA Tooling.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for Autonomous Bug Bisect Agent`.
  - **Commit 2:** Message: `Add mock git log parser`.
  - **Commit 3:** Message: `Implement LLM anomaly detection logic`.

## 5. Security & Edge Cases
- **Token Limits on Diffs:** Git diffs can be enormous. The agent must gracefully handle large logs by instructing the user to narrow the bisect window if the JSON payload is too large for the context window.
