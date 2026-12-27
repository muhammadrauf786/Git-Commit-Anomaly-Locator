# Git Commit Anomaly Locator: LLM Diff Reading for Culprit Commits

A small Python experiment that asks a language model to read a JSON log of commit messages and diffs, compare them with a bug description, and name the commit that likely introduced the bug.

Full write-up: https://muhammadrauf.com/git-bisect-ai-find-culprit-commit/

## Scope, read first

This does not run Git, check out revisions, run tests, or perform a real bisect search. It reads a JSON simulation of a log and sends the whole payload to the model in one prompt. Without the package or API key it returns a fixed mock verdict blaming commit e5f6g7h8, even for an empty log, a wrong shaped log, an unrelated bug, or an empty bug description, and still exits with success. Treat every verdict as a suspect to confirm with a test, never as proof.

## Features

- Loads a JSON array of commits with hash, message, and diff fields
- Sends the bug description and full log to the model for culprit reasoning
- Asks for a culprit hash plus explanation format
- Bundled three commit sample with an obvious database return bug
- Placeholder mock verdict when the package or API key is missing

## Installation

```bash
git clone https://github.com/muhammadrauf786/Git-Commit-Anomaly-Locator.git
cd Git-Commit-Anomaly-Locator
pip install -r requirements.txt
python src/bug_bisect_agent.py --log mock_git_log.json --bug "The login endpoint is returning a 500 error because of a missing database connection object."
```

Set OPENAI_API_KEY in your environment for a live verdict. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists and passed in the 2026-12-27 check. Probes that day found the fixed mock blaming e5f6g7h8 for a colour bug, an empty list, a single object, and an empty bug description, all with exit code zero. Malformed and missing files exit with code one. Live model verdicts were not verified because the package was unavailable in the check environment.

## Limitations

- No Git integration, checkout, test running, or binary search: diff reading only
- Fixed mock culprit without package or key, even with no evidence in the input
- Input shape unvalidated: empty or wrong shaped JSON is accepted
- Output hash never checked against the supplied commits, no insufficient evidence option
- Whole log sent at once: no token counting, filtering, summarisation, or size guard
- Diffs sent unredacted: secrets and personal data are not scanned, prompt injection is not isolated
- Model errors are printed as results with a success exit code
- Unpinned openai dependency, hardcoded older model, mixed old and new client setup, no timeout or retry

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Input validation, honest placeholder errors, hash checking, and a confirmation test step are the highest value first fixes.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
