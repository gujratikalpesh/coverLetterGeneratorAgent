# Cover Letter Generator Agent

A small CLI tool that extracts what an employer is prioritising from a job posting and generates a tailored cover letter using OpenAI (via LangChain bindings).

This repository contains a lightweight script: `cover_letter_generator.py` that accepts a job posting and a short candidate background, extracts prioritized selling points, and composes a concise cover letter.

**Use Case**
- Input: Job posting text + short candidate background
- Output: Prioritised selling points and a ready-to-send cover letter (3–4 paragraphs)

## Contents
- `cover_letter_generator.py` — main script
- `.env` — (optional) environment file for `OPENAI_API_KEY`
- `requirements.txt` — Python dependencies

## Requirements
- Python 3.10+ (tested on 3.11/3.12)
- An OpenAI API key with access to the configured models
- Virtual environment (recommended)

Python packages (install via pip):

```bash
pip install -r requirements.txt
```

If you prefer to install manually, ensure these (or similar) packages are installed:
- langchain-core / langchain_openai (as used in this workspace)
- python-dotenv

Note: The repository uses the `langchain_openai` / `langchain_core` APIs present in your environment. If your LangChain/OpenAI client versions differ, some call signatures may vary (see Troubleshooting).

## Environment
Create a `.env` file in the project root with your OpenAI key:

```
OPENAI_API_KEY=sk-...
```

Ensure `.env` is not committed to version control.

## Quick Start
1. Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate
```

2. Install requirements:

```bash
pip install -r requirements.txt
```

3. Add your OpenAI API key to `.env`.

4. Run the script:

```bash
python cover_letter_generator.py
```

Follow the prompts: paste the job posting, then paste a short summary of your background. The script will print the extracted priorities and the generated cover letter.

## Example Interaction
- Paste the job posting (multi-line paste allowed).
- Paste a short summary of your background (2–4 sentences).

The script will output:
- `=== extract_job_priorities output ===` — the prioritized selling points
- `=== write_cover_letter output ===` — the generated cover letter

Then it will print the final cover letter again.

## Troubleshooting
- TypeError: `StructuredTool` object is not callable
  - Cause: the `@tool` decorator from LangChain wraps functions into StructuredTool objects. If you call a decorated function directly, it may not behave like a normal function depending on version. In this repository the main script uses plain functions for the CLI flow to avoid that issue.

- Error: `'dict' object has no attribute 'content'`
  - Cause: Some LangChain agent invocation variants return plain dicts instead of response objects. The script handles both common variants; if you still see this error, check your LangChain version.

- Missing credentials / OpenAI errors
  - Ensure `OPENAI_API_KEY` is set and correct. Check network access.

- Model or API mismatches
  - If the script fails at `ChatOpenAI(...)` or `.invoke(...)`, confirm your installed versions of `langchain-core`, `langchain_openai`, and `openai`. API signatures change across versions.

## Notes & Recommendations
- Keep your `OPENAI_API_KEY` secret. Use environment variables or secret managers in production.
- For reproducible behavior, pin your dependencies in `requirements.txt`.
- If you want to integrate this into a web app or GUI, extract the core functions (`extract_job_priorities` and `write_cover_letter`) into a module and call them from your server code instead of the CLI entrypoint.

## Next Steps / Improvements
- Add unit tests for the prompt templates and output parsing.
- Add a `--batch` mode to accept multiple job postings.
- Support alternative LLM backends or local LLMs.

## Contact
If you need help adjusting the script to a different LangChain/OpenAI client version or want enhancements, open an issue or message the repository owner.
